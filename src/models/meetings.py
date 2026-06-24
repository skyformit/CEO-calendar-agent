"""
Meeting Model.

Represents a calendar meeting or invitation
retrieved from Microsoft Outlook.
"""

from datetime import datetime
from typing import List
from typing import Optional

from pydantic import BaseModel
from pydantic import Field


class Meeting(BaseModel):
    """
    Calendar meeting information.
    """

    # ==========================================================
    # Microsoft Graph Information
    # ==========================================================

    event_id: Optional[str] = Field(
        default=None,
        description="Microsoft Graph event identifier."
    )

    # ==========================================================
    # Meeting Details
    # ==========================================================

    subject: str = Field(
        description="Meeting title."
    )

    organizer: str = Field(
        description="Organizer email address."
    )

    organizer_name: Optional[str] = Field(
        default=None,
        description="Organizer display name."
    )

    attendees: List[str] = Field(
        default_factory=list,
        description="Meeting attendees."
    )

    external_attendees: List[str] = Field(
        default_factory=list,
        description="External attendees."
    )

    # ==========================================================
    # Scheduling Information
    # ==========================================================

    start_time: datetime = Field(
        description="Meeting start time."
    )

    end_time: datetime = Field(
        description="Meeting end time."
    )

    location: Optional[str] = Field(
        default=None,
        description="Meeting location."
    )

    meeting_link: Optional[str] = Field(
        default=None,
        description="Teams or online meeting URL."
    )

    # ==========================================================
    # Meeting Content
    # ==========================================================

    body_preview: Optional[str] = Field(
        default=None,
        description="Meeting description preview."
    )

    meeting_type: Optional[str] = Field(
        default=None,
        description=(
            "Meeting category such as "
            "BOARD, CUSTOMER, VENDOR, "
            "INTERNAL, LEADERSHIP."
        )
    )

    importance: Optional[str] = Field(
        default=None,
        description=(
            "Outlook importance value "
            "(Low, Normal, High)."
        )
    )

    # ==========================================================
    # Recurrence Information
    # ==========================================================

    is_recurring: bool = Field(
        default=False,
        description="Recurring meeting flag."
    )

    recurrence_pattern: Optional[str] = Field(
        default=None,
        description=(
            "Recurrence pattern such as "
            "Daily, Weekly, Monthly."
        )
    )

    # ==========================================================
    # Agent Processing Information
    # ==========================================================

    priority_score: Optional[int] = Field(
        default=None,
        ge=0,
        le=100,
        description="Calculated priority score."
    )

    is_protected: bool = Field(
        default=False,
        description=(
            "Protected commitment that "
            "cannot be displaced automatically."
        )
    )

    has_conflict: bool = Field(
        default=False,
        description="Scheduling conflict detected."
    )

    requires_ceo: bool = Field(
        default=False,
        description=(
            "Indicates whether CEO presence "
            "is mandatory."
        )
    )

    # ==========================================================
    # Invitation Status
    # ==========================================================

    status: str = Field(
        default="Pending",
        description=(
            "Meeting status such as "
            "Pending, Accepted, Declined, "
            "Tentative."
        )
    )

    # ==========================================================
    # Outlook / Microsoft Graph Information
    # ==========================================================

    response_status: str = Field(
        default="Pending",
        description=(
            "CEO response status. "
            "Accepted, Declined, Tentative, Pending."
        )
    )

    event_status: str = Field(
        default="Confirmed",
        description=(
            "Current event lifecycle state. "
            "Confirmed, Cancelled, Draft."
        )
    )

    timezone: str = Field(
        default="UTC",
        description="Meeting timezone."
    )

    event_web_link: str | None = Field(
        default=None,
        description=(
            "Microsoft Graph event URL."
        )
    )

    meeting_url: str | None = Field(
        default=None,
        description=(
            "Teams or online meeting URL."
        )
    )

    source_system: str = Field(
        default="Microsoft Graph",
        description=(
            "Source calendar system."
        )
    )