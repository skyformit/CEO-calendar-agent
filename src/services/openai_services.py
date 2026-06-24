"""
OpenAI Service for CEO Calendar Agent.
Provides AI intelligence for meeting analysis, summarization, and daily briefings.
"""

import logging
import json
from typing import List, Dict, Any, Optional, Union
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type
from jsonschema import validate, ValidationError
from pydantic import BaseModel

from openai import AzureOpenAI, APIError, APIConnectionError, RateLimitError, APITimeoutError
from src.config.settings import get_settings
from src.models.meetings import Meeting

logger = logging.getLogger(__name__)

MAX_ALLOWED_TOKENS = 4096

class OpenAIException(Exception):
    """Custom exception for OpenAI Service errors."""
    pass

class ConfigurationError(Exception):
    """Custom exception for missing Azure OpenAI configuration."""
    pass

# --- Pydantic Response Models ---

class TokenUsage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int

class OpenAIResponse(BaseModel):
    content: str
    usage: TokenUsage

class PriorityAnalysis(BaseModel):
    score: int
    reason: str
    priority: str

class InvitationAnalysis(BaseModel):
    meeting_type: str
    strategic_topics: List[str]
    priority: str
    summary: str

class BriefingResponse(BaseModel):
    overview: str
    summaries: List[str]
    conflicts: List[str]
    reminders: List[str]

# --------------------------------

def create_retry_decorator():
    return retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((RateLimitError, APIConnectionError, APITimeoutError, APIError)),
        reraise=True
    )

class OpenAIService:
    def __init__(self):
        self.settings = get_settings()
        
        # Priority 6: Configuration validation
        if not getattr(self.settings, 'openai_api_key', None) or self.settings.openai_api_key == 'dummy-key':
            raise ConfigurationError("Missing or invalid openai_api_key")
        if not getattr(self.settings, 'openai_endpoint', None) or self.settings.openai_endpoint == 'https://dummy.openai.azure.com/':
            raise ConfigurationError("Missing or invalid openai_endpoint")
        if not getattr(self.settings, 'openai_deployment_name', None):
            raise ConfigurationError("Missing or invalid openai_deployment_name")

        self.client = AzureOpenAI(
            api_key=self.settings.openai_api_key,
            api_version="2023-12-01-preview",
            azure_endpoint=self.settings.openai_endpoint
        )
        self.deployment_name = self.settings.openai_deployment_name

    def health_check(self) -> bool:
        """Verify OpenAI connectivity."""
        try:
            self.generate_text(prompt="Hi", max_tokens=5)
            return True
        except Exception as e:
            logger.error(f"OpenAI Health Check failed: {e}")
            return False

    @create_retry_decorator()
    def generate_text(self, prompt: str, system_prompt: Optional[str] = None, temperature: float = 0.7, max_tokens: int = 500, response_format: Optional[Dict[str, str]] = None) -> OpenAIResponse:
        """Generic text generation wrapper."""
        # Priority 3: Empty Prompt Validation
        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty or whitespace.")
            
        # Priority 4: Max Token Safety
        if max_tokens > MAX_ALLOWED_TOKENS:
            raise ValueError(f"max_tokens exceeds MAX_ALLOWED_TOKENS ({MAX_ALLOWED_TOKENS}).")

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        kwargs = {
            "model": self.deployment_name,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        # Priority 7: JSON Response Enforcement
        if response_format:
            kwargs["response_format"] = response_format

        try:
            response = self.client.chat.completions.create(**kwargs)
            
            usage_dict = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
            if response.usage:
                usage_dict = {
                    "prompt_tokens": response.usage.prompt_tokens,
                    "completion_tokens": response.usage.completion_tokens,
                    "total_tokens": response.usage.total_tokens
                }
                logger.info(f"Token usage - Prompt: {usage_dict['prompt_tokens']}, Completion: {usage_dict['completion_tokens']}, Total: {usage_dict['total_tokens']}")

            content = response.choices[0].message.content
            if not content:
                raise OpenAIException("Received empty response from OpenAI.")
            
            return OpenAIResponse(
                content=content.strip(),
                usage=TokenUsage(**usage_dict)
            )
            
        except (RateLimitError, APIConnectionError, APITimeoutError, APIError) as e:
            logger.warning(f"OpenAI API Transient Error: {e}")
            raise
        except OpenAIException:
            raise
        except Exception as e:
            logger.error(f"OpenAI Generation Error: {e}")
            raise OpenAIException(f"Failed to generate text: {e}")

    @create_retry_decorator()
    def generate_json(
        self,
        prompt: str,
        json_schema: Optional[Dict] = None
        ) -> Union[Dict[str, Any], List[Any]]:
        """
        Generic structured output helper.
        """

        system_prompt = (
            "You are a precise data extraction system. "
            "You must return ONLY a valid JSON object "
            "or array."
        )

        if json_schema:

            system_prompt += (
                "\n\nAdhere strictly to this "
                f"JSON schema:\n"
                f"{json.dumps(json_schema)}"
            )

        try:

            response = self.generate_text(
                prompt,
                system_prompt=system_prompt,
                temperature=0.1,
                response_format={
                    "type": "json_object"
                }
            )

        except Exception:

            logger.warning(
                "JSON mode not supported. "
                "Falling back to standard completion."
            )

            response = self.generate_text(
                prompt,
                system_prompt=system_prompt,
                temperature=0.1,
            )

        try:

            text = (
                response.content
                .replace(
                    "```json",
                    ""
                )
                .replace(
                    "```",
                    ""
                )
                .strip()
            )

            result = json.loads(
                text
            )

            if json_schema:

                validate(
                    instance=result,
                    schema=json_schema,
                )

            return result

        except json.JSONDecodeError as e:

            logger.error(
                f"Failed to parse JSON response: "
                f"{e}"
            )

            raise OpenAIException(
                f"Malformed JSON response: "
                f"{e}"
            )

        except ValidationError as e:

            logger.error(
                f"JSON schema validation "
                f"failed: {e}"
            )

            raise OpenAIException(
                f"JSON Schema validation "
                f"error: {e.message}"
            )

    def summarize_meeting(self, meeting: Meeting) -> OpenAIResponse:
        """Summarize a meeting."""
        prompt = f"Summarize this meeting into a concise, single-sentence summary:\nSubject: {meeting.subject}\nBody: {meeting.body_preview}\nOrganizer: {meeting.organizer}"
        return self.generate_text(prompt, temperature=0.3, max_tokens=100)

    def extract_strategic_topics(self, subject: str, body: str) -> List[str]:
        """Extract strategic topics from meeting details."""
        schema = {
            "type": "object",
            "properties": {
                "topics": {
                    "type": "array",
                    "items": {"type": "string"}
                }
            },
            "required": ["topics"]
        }
        prompt = f"Extract a list of strategic business topics from the following meeting.\n\nSubject: {subject}\nBody: {body}"
        result = self.generate_json(prompt, json_schema=schema)
        return result.get("topics", [])

    def calculate_priority_assistance(self, meeting: Meeting) -> PriorityAnalysis:
        """AI-assisted priority recommendation."""
        schema = {
            "type": "object",
            "properties": {
                "score": {"type": "integer", "minimum": 0, "maximum": 100},
                "reason": {"type": "string"},
                "priority": {"type": "string", "enum": ["HIGH", "MEDIUM", "LOW"]}
            },
            "required": ["score", "reason", "priority"]
        }
        
        # Priority 9: Enrichment
        external_count = sum(1 for a in meeting.attendees if "company.com" not in a.lower()) if meeting.attendees else 0

        
        prompt = (
            f"Analyze this meeting and recommend a priority score.\n"
            f"Subject: {meeting.subject}\n"
            f"Organizer: {meeting.organizer}\n"
            f"Total Attendees: {len(meeting.attendees) if meeting.attendees else 0}\n"
            f"External Attendees: {external_count}\n"
            f"Body: {meeting.body_preview}\n"
        )
        result = self.generate_json(prompt, json_schema=schema)
        return PriorityAnalysis(**result)

    def generate_conflict_explanation(self, incoming_meeting: Meeting, existing_meeting: Meeting) -> OpenAIResponse:
        """Generate human-readable conflict explanation."""
        prompt = (
            f"Explain why the incoming meeting might be more or less important than the existing meeting.\n"
            f"Incoming: {incoming_meeting.subject} by {incoming_meeting.organizer}\n"
            f"Existing: {existing_meeting.subject} by {existing_meeting.organizer}"
        )
        return self.generate_text(prompt, temperature=0.5, max_tokens=150)

    def generate_rejection_email(self, meeting: Meeting, reason: str) -> OpenAIResponse:
        """Generate professional rejection email text."""
        prompt = f"Write a brief, polite email declining the following meeting invitation.\nMeeting: {meeting.subject}\nReason: {reason}\nKeep it professional and concise."
        return self.generate_text(prompt, temperature=0.5, max_tokens=200)

    def generate_daily_briefing(self, meetings: List[Meeting]) -> BriefingResponse:
        """Generate structured CEO daily briefing."""
        # Priority 8: Enrichment
        meetings_data = []
        for m in meetings:
            external_count = sum(1 for a in m.attendees if "company.com" not in a.lower()) if m.attendees else 0
            meetings_data.append({
                "subject": m.subject,
                "start": str(m.start_time),
                "organizer": m.organizer,
                "attendees": len(m.attendees) if m.attendees else 0,
                "external_attendees": external_count,
                "importance": m.importance if hasattr(m, 'importance') else "Normal"
            })
            
        schema = {
            "type": "object",
            "properties": {
                "overview": {"type": "string"},
                "summaries": {"type": "array", "items": {"type": "string"}},
                "conflicts": {"type": "array", "items": {"type": "string"}},
                "reminders": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["overview", "summaries", "conflicts", "reminders"]
        }
            
        prompt = f"Create a structured daily briefing for the CEO based on the following schedule:\n{json.dumps(meetings_data, indent=2)}\n"
        result = self.generate_json(prompt, json_schema=schema)
        return BriefingResponse(**result)

    def analyze_invitation(self, meeting: Meeting) -> InvitationAnalysis:
        """Analyze an incoming invitation."""
        schema = {
            "type": "object",
            "properties": {
                "meeting_type": {"type": "string"},
                "strategic_topics": {"type": "array", "items": {"type": "string"}},
                "priority": {"type": "string", "enum": ["HIGH", "MEDIUM", "LOW"]},
                "summary": {"type": "string"}
            },
            "required": ["meeting_type", "strategic_topics", "priority", "summary"]
        }
        prompt = f"Analyze this meeting invitation:\nSubject: {meeting.subject}\nBody: {meeting.body_preview}"
        result = self.generate_json(prompt, json_schema=schema)
        return InvitationAnalysis(**result)
