# TC002 - Meeting Conflict Scenario

## Objective

Validate conflict detection.

---
# TC002 - Meeting Conflict Scenario

## Introduction

This test validates the conflict detection and conflict resolution capabilities of the CEO Calendar Agent.

The scenario represents two meetings scheduled for the same time slot. The system must identify the scheduling conflict, compare the business importance of both meetings, determine which meeting should be retained, and generate appropriate recommendations.

This test demonstrates the intelligence of the scheduling engine by showing that the system can make business-driven decisions rather than treating all conflicts equally.

### Services Validated

* Graph Service
* Calendar Service
* Conflict Service
* Priority Service
* Conflict Resolution Service
* Decision Service
* Briefing Service

### Business Scenario

A Customer Review meeting and a Leadership Meeting are scheduled at the same time. The system evaluates both meetings, determines that the Leadership Meeting has a higher priority score, retains it for review, and recommends declining the lower-priority meeting.

## Mock Outlook Calendar Data

| Time  | Subject            | Type       |
| ----- | ------------------ | ---------- |
| 10:00 | Customer Review    | CUSTOMER   |
| 10:00 | Leadership Meeting | LEADERSHIP |

---

## Given

Two meetings occur at the same time.

---

## Services Involved

Calendar Service

Conflict Service

Priority Service

Decision Service

Briefing Service

---

## Expected Processing

Conflict Service detects overlap.

Conflict Result:

True

Reason:

Schedule overlap

---

## Priority Comparison

Customer:

30

Leadership:

40

Leadership wins.

---

## Expected Decisions

Leadership Meeting:

Review

Customer Meeting:

Decline

---

## Expected Briefing

Conflicts: 1

Review Required: 1

Declined: 1

---

## Success Criteria

Conflict detected correctly.

Higher-priority meeting retained.
