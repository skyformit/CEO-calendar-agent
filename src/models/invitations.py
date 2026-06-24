"""
Invitation Model.

Represents an incoming calendar invitation
received from Microsoft Outlook.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel
from pydantic import Field

from src.models.meetings import Meeting


class Invitation(BaseModel):
    """
    Calendar invitation received by the CEO.

    Attributes:
        invitation_id:
            Unique invitation identifier.

        meeting:
            Associated meeting information.

        received_at:
            Timestamp when invitation was received.

        organizer_email:
            Email address of the organizer.

        organizer_name:
            Display name of the organizer.

        source:
            Source system that generated
            the invitation.

        response_required:
            Indicates whether a response
            is required.

        response_status:
            Current response state.

        evaluated_at:
            Timestamp when the invitation
            was evaluated by the agent.

        evaluation_reason:
            Explanation for the final
            decision.
    """

    # ==========================================================
    # Invitation Information
    # ==========================================================

    invitation_id: str = Field(
        description="Unique invitation identifier."
    )

    meeting: Meeting = Field(
        description="Associated meeting."
    )

    received_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Invitation received timestamp."
    )

    # ==========================================================
    # Organizer Information
    # ==========================================================

    organizer_email: str = Field(
        description="Organizer email address."
    )

    organizer_name: Optional[str] = Field(
        default=None,
        description="Organizer display name."
    )

    # ==========================================================
    # Source Information
    # ==========================================================

    source: str = Field(
        default="Microsoft Outlook",
        description="Invitation source."
    )

    # ==========================================================
    # Response Handling
    # ==========================================================

    response_required: bool = Field(
        default=True,
        description="Indicates whether response is required."
    )

    response_status: str = Field(
        default="Pending",
        description=(
            "Invitation response status "
            "(Pending, Accepted, Declined, "
            "Tentative)."
        )
    )

    # ==========================================================
    # Agent Processing
    # ==========================================================

    evaluated_at: Optional[datetime] = Field(
        default=None,
        description="Evaluation timestamp."
    )

    evaluation_reason: Optional[str] = Field(
        default=None,
        description="Reason for decision."
    )

    # ==========================================================
    # Audit Information
    # ==========================================================

    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Record creation timestamp."
    )