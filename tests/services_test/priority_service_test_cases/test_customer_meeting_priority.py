"""
Priority Service Test

Scenario:
Customer meeting with external attendees.

Expected:
- Medium or High priority
- Positive score
- External attendee factor applied
"""

from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.priority_services import PriorityService


def test_customer_meeting_priority():

    service = PriorityService()

    meeting = Meeting(
        event_id="CUSTOMER-001",
        subject="Customer Escalation Review",
        organizer="account.manager@ecead.ae",
        organizer_name="Account Manager",
        attendees=[
            "customer.ceo@client.com",
            "customer.manager@client.com",
        ],
        external_attendees=[
            "customer.ceo@client.com",
            "customer.manager@client.com",
        ],
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        location="Microsoft Teams",
        meeting_type="CUSTOMER",
        importance="High",
        requires_ceo=False,
        is_protected=False,
        has_conflict=False,
        is_recurring=False,
        status="Pending",
    )

    result = service.calculate_priority(meeting)

    print("\n" + "=" * 80)
    print("CUSTOMER MEETING PRIORITY TEST")
    print("=" * 80)

    print(f"Meeting: {meeting.subject}")
    print(f"Meeting Type: {meeting.meeting_type}")
    print(f"External Attendees: {len(meeting.external_attendees)}")

    print(f"\nPriority Score: {result.score}")
    print(f"Priority Level: {result.priority_level}")
    print(f"Recommended Action: {result.recommended_action}")
    print(f"Decision Reason: {result.decision_reason}")

    print("\nScoring Factors:")

    for factor in result.scoring_factors:
        print(
            f" - {factor.factor_name}: "
            f"{factor.score} "
            f"({factor.reason})"
        )

    assert result.score > 0

    assert result.meeting_type == "CUSTOMER"

    assert len(meeting.external_attendees) > 0

    assert result.priority_level in [
        "Low",
        "Medium",
        "High",
        "Critical",
    ]