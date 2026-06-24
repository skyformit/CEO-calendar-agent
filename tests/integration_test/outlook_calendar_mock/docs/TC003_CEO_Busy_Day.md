# TC003 - CEO Busy Day

## Objective

Validate handling of a heavily loaded executive calendar and ensure that meetings are prioritized, evaluated, and included in the executive briefing correctly.

---
# TC003 - CEO Busy Day

## Introduction

This test validates the system's ability to process and evaluate a heavily loaded executive calendar.

The scenario represents a day where the CEO has multiple meetings spanning different business functions, including board reviews, leadership discussions, customer escalations, investor meetings, vendor reviews, and internal synchronization sessions.

The objective is to ensure that the system can consistently prioritize and evaluate a large number of meetings while generating an accurate executive briefing.

### Services Validated

* Graph Service
* Calendar Service
* Priority Service
* Decision Service
* Briefing Service

### Business Scenario

The CEO has a fully booked calendar containing six meetings of varying business importance. The system must evaluate every meeting independently, generate decisions for each invitation, and provide a consolidated executive summary highlighting the meetings that require attention.

## Mock Outlook Calendar Data

| Time  | Subject             | Type       |
| ----- | ------------------- | ---------- |
| 08:00 | Leadership Review   | LEADERSHIP |
| 09:00 | Board Meeting       | BOARD      |
| 10:00 | Customer Escalation | CUSTOMER   |
| 11:00 | Investor Call       | BOARD      |
| 14:00 | Vendor Review       | VENDOR     |
| 16:00 | Internal Sync       | INTERNAL   |

---

## Given

* Six meetings exist in the CEO calendar.
* No meetings overlap.
* No protected meetings exist.
* No CEO-required meetings exist.
* No scheduling conflicts are detected.

---

## Services Involved

### Graph Service

Retrieves calendar events from Outlook (mocked for this test).

### Calendar Service

Converts Outlook events into Meeting models.

### Conflict Service

Validates scheduling conflicts.

### Priority Service

Calculates business priority based on meeting type.

### Decision Service

Determines the appropriate meeting response.

### Briefing Service

Generates the executive summary and recommendations.

---

## Expected Priority Scores

| Meeting             | Score |
| ------------------- | ----- |
| Leadership Review   | 40    |
| Board Meeting       | 50    |
| Customer Escalation | 30    |
| Investor Call       | 50    |
| Vendor Review       | 10    |
| Internal Sync       | 5     |

---

## Expected Priority Levels

| Meeting             | Priority Level |
| ------------------- | -------------- |
| Leadership Review   | Low            |
| Board Meeting       | Medium         |
| Customer Escalation | Low            |
| Investor Call       | Medium         |
| Vendor Review       | Low            |
| Internal Sync       | Low            |

---

## Expected Decisions

| Meeting             | Decision | Reason                  |
| ------------------- | -------- | ----------------------- |
| Leadership Review   | Decline  | Low-priority meeting    |
| Board Meeting       | Review   | Medium-priority meeting |
| Customer Escalation | Decline  | Low-priority meeting    |
| Investor Call       | Review   | Medium-priority meeting |
| Vendor Review       | Decline  | Low-priority meeting    |
| Internal Sync       | Decline  | Low-priority meeting    |

---

## Expected Workflow

### Step 1 – Calendar Retrieval

Graph Service returns six Outlook calendar events.

### Step 2 – Conflict Analysis

Conflict Service evaluates all meetings.

Result:

* Conflicts Detected: 0
* Conflict Reason: No conflict detected

### Step 3 – Priority Calculation

Priority Service assigns scores and priority levels based on meeting type.

### Step 4 – Decision Generation

Decision Service evaluates each meeting and generates responses.

Expected Results:

* Review: 2
* Decline: 4
* Accept: 0
* Tentative: 0

### Step 5 – Executive Briefing

Briefing Service generates an executive summary using the calculated decisions.

---

## Expected Briefing

Total Meetings: 6

Accepted: 0

Tentative: 0

Declined: 4

Review Required: 2

Conflicts: 0

---

## Expected Recommendations

* Review Board Meeting.
* Review Investor Call.

---

## Success Criteria

* All six meetings are processed successfully.
* No conflicts are detected.
* Priority scores match documented business rules.
* Board Meeting is marked for review.
* Investor Call is marked for review.
* Four meetings are declined.
* Executive briefing is generated successfully.
* Workflow completes without errors.
