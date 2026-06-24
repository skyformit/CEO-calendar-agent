"""
Notification Service for CEO Calendar Agent.
Handles outbound communications via Microsoft Graph (Email) and future Teams integrations.
"""

import logging
import uuid
import re
import html

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type

from src.services.graph_services import GraphService
from src.services.openai_services import OpenAIService, OpenAIException
from src.models.meetings import Meeting
from src.config.settings import get_settings

logger = logging.getLogger(__name__)

class NotificationException(Exception):
    """Custom exception for Notification Service errors."""
    pass

# --- Core Models ---

class NotificationResult(BaseModel):
    success: bool
    notification_type: str
    recipient: str
    message_id: Optional[str] = None
    timestamp: datetime
    error: Optional[str] = None

class EmailPayload(BaseModel):
    to: str = Field(min_length=5)
    subject: str = Field(min_length=1)
    body: str = Field(min_length=1)
    is_html: bool = True

class BriefingNotification(BaseModel):
    recipient: str
    briefing_content: str
    delivery_channel: str

# --- Resilience ---

def create_notification_retry():
    return retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((Exception,)),
        reraise=True
    )

# --- Service Class ---

class NotificationService:
    def __init__(self, graph_service: GraphService, openai_service: OpenAIService):
        self.settings = get_settings()
        self.graph_service = graph_service
        self.openai_service = openai_service
        
        # Determine internal routing target for alerts/briefings
        self.ceo_email = getattr(self.settings, 'ceo_email', 'ceo@company.com')

    def health_check(self) -> bool:
        """Verify health of underlying Graph and OpenAI services."""
        graph_ok = self.graph_service.health_check()
        openai_ok = self.openai_service.health_check()
        return graph_ok and openai_ok

    def log_notification(self, result: NotificationResult):
        """Audit logging for all outbound notifications."""
        if result.success:
            logger.info(f"[AUDIT] notification type='{result.notification_type}' sent to='{result.recipient}' message_id='{result.message_id}' timestamp='{result.timestamp.isoformat()}'")
        else:
            logger.error(f"[AUDIT ERROR] notification type='{result.notification_type}' to='{result.recipient}' failed: {result.error} timestamp='{result.timestamp.isoformat()}'")

    @create_notification_retry()
    def send_email(self, payload: EmailPayload) -> NotificationResult:
        """Send email through Microsoft Graph API."""
        email_regex = re.compile(
            r"^[\w\.\+\-]+@[\w\-]+\.[\w\.\-]+$"
        )        

        if (
            not payload.to
            or not email_regex.match(
                payload.to
                )
            ):
            raise NotificationException(
                "Invalid recipient email address."
            )
        if not payload.subject.strip():
            raise NotificationException("Subject cannot be empty.")
        if not payload.body.strip():
            raise NotificationException("Body cannot be empty.")
            
        start_time = datetime.now()

        # Construct Graph API /me/sendMail payload
        graph_payload = {
            "message": {
                "subject": payload.subject,
                "body": {
                    "contentType": "HTML" if payload.is_html else "Text",
                    "content": payload.body
                },
                "toRecipients": [
                    {
                        "emailAddress": {
                            "address": payload.to
                        }
                    }
                ]
            },
            "saveToSentItems": "true"
        }

        try:
            # /me/sendMail returns 202 Accepted with no body on success.
            # Using _make_request from GraphService
            self.graph_service._make_request("POST", "me/sendMail", json=graph_payload)
            
            result = NotificationResult(
                success=True,
                notification_type="Email",
                recipient=payload.to,
                message_id=str(
                    uuid.uuid4()
                ),  # Graph /sendMail doesn't return ID immediately unless requested differently
                timestamp=datetime.now(),
                error=None
            )
            
            duration = (datetime.now() - start_time).total_seconds()
            logger.info(f"Email sent successfully to {payload.to} in {duration}s")
            
            self.log_notification(result)
            return result
            
        except Exception as e:
            logger.error(f"Mail delivery failed: {e}")
            result = NotificationResult(
                success=False,
                notification_type="Email",
                recipient=payload.to,
                timestamp=datetime.now(),
                error=str(e)
            )
            self.log_notification(result)
            
            # Re-raise known errors for tenacity to pick up
            if "timeout" in str(e).lower() or "connection" in str(e).lower() or "50" in str(e) or "429" in str(e):
                raise
                
            raise NotificationException(f"Failed to send email: {e}")

    def send_confirmation_request(self, meeting: Meeting) -> NotificationResult:
        """Send CEO a request for confirmation of an invitation."""
        analysis = self.openai_service.analyze_invitation(meeting)
        
        safe_subject = html.escape(
        meeting.subject or ""
        )

        safe_organizer = html.escape(
            meeting.organizer or ""
        )

        safe_priority = html.escape(
            str(
                analysis.priority
            )
        )

        safe_summary = html.escape(
                analysis.summary or ""
            )

        body = f"""
        <h3>Meeting Confirmation Required</h3>
        <p><b>Subject:</b> {safe_subject}</p>
        <p><b>Organizer:</b> {safe_organizer}</p>
        <p><b>Priority Recommendation:</b> {safe_priority}</p>
        <p><b>Summary:</b> {safe_summary}</p>
        <br/>
        <p>
        <i>
        Instructions: Please accept or decline
        the meeting in Outlook.
        </i>
        </p>
        """
        
        payload = EmailPayload(
            to=self.ceo_email,
            subject=f"Action Required: Confirm Meeting '{meeting.subject}'",
            body=body,
            is_html=True
        )
        return self.send_email(payload)

    def send_rejection_notification(self, meeting: Meeting, reason: str) -> NotificationResult:
        """Send a polite rejection email to the meeting organizer."""
        email_content = self.openai_service.generate_rejection_email(meeting, reason)
        
        payload = EmailPayload(
            to=meeting.organizer,
            subject=f"Declined: {meeting.subject}",
            body=html.escape(
                email_content.content or ""
            ).replace(
                '\n',
                '<br/>'
            ),
            is_html=True
        )
        return self.send_email(payload)

    def send_acceptance_notification(self, meeting: Meeting) -> NotificationResult:
        """Send acceptance acknowledgment to the organizer."""
        safe_subject = html.escape(
        meeting.subject or ""
        )

        body = (
            f"Hello,\n\n"
            f"I have accepted the invitation "
            f"for '{safe_subject}'.\n\n"
            f"Looking forward to it."
        )
        payload = EmailPayload(
            to=meeting.organizer,
            subject=f"Accepted: {meeting.subject}",
            body=body.replace('\n', '<br/>'),
            is_html=True
        )
        return self.send_email(payload)

    def send_daily_briefing(self, meetings: List[Meeting]) -> NotificationResult:
        """Send structured daily briefing to CEO."""
        briefing = self.openai_service.generate_daily_briefing(meetings)
        
        # Build HTML content
        html_content = f"<h2>Daily Calendar Briefing</h2><p><b>Overview:</b> {html.escape(briefing.overview)}</p>"
        
        if briefing.summaries:
            html_content += "<h3>Meeting Summaries</h3><ul>"
            for s in briefing.summaries:
                html_content += f"<li>{html.escape(s)}</li>"
            html_content += "</ul>"
            
        if briefing.conflicts:
            html_content += "<h3>Active Conflicts</h3><ul>"
            for c in briefing.conflicts:
                html_content += f"<li><span style='color:red'>{html.escape(c)}</span></li>"
            html_content += "</ul>"
            
        if briefing.reminders:
            html_content += "<h3>Reminders</h3><ul>"
            for r in briefing.reminders:
                html_content += f"<li>{html.escape(r)}</li>"
            html_content += "</ul>"
            
        payload = EmailPayload(
            to=self.ceo_email,
            subject=f"Daily CEO Calendar Briefing - {datetime.now().strftime('%Y-%m-%d')}",
            body=html_content,
            is_html=True
        )
        return self.send_email(payload)

    def send_conflict_alert(self, incoming_meeting: Meeting, conflicting_meeting: Meeting) -> NotificationResult:
        """Send conflict alert to CEO."""
        explanation = self.openai_service.generate_conflict_explanation(incoming_meeting, conflicting_meeting)
        
        safe_incoming_subject = html.escape(
            incoming_meeting.subject or ""
        )

        safe_incoming_organizer = html.escape(
            incoming_meeting.organizer or ""
        )

        safe_conflicting_subject = html.escape(
            conflicting_meeting.subject or ""
        )

        safe_conflicting_organizer = html.escape(
            conflicting_meeting.organizer or ""
        )

        safe_explanation = html.escape(
            explanation.content or ""
        )

        body = f"""
        <h3 style='color:red'>Calendar Conflict Alert</h3>

        <p>
        A new invitation conflicts with an
        existing commitment.
        </p>

        <h4>Incoming Request:</h4>

        <p>
        {safe_incoming_subject}
        by
        {safe_incoming_organizer}
        </p>

        <h4>Existing Commitment:</h4>

        <p>
        {safe_conflicting_subject}
        by
        {safe_conflicting_organizer}
        </p>

        <hr/>

        <h4>AI Conflict Analysis:</h4>

        <p>
        {safe_explanation}
        </p>

        <br/>

        <p>
        <i>
        Please resolve this conflict in your
        calendar.
        </i>
        </p>
        """
        
        payload = EmailPayload(
            to=self.ceo_email,
            subject=f"Conflict Alert: {incoming_meeting.subject}",
            body=body,
            is_html=True
        )
        return self.send_email(payload)

    def send_teams_message(self):
        """Phase 2: Send Microsoft Teams notification."""
        raise NotImplementedError("Teams integration is planned for Phase 2.")
