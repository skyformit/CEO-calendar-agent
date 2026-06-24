# TC004 - Protected Board Meeting

## Objective

Validate highest-priority meeting behavior.

---
# TC004 - Board Meeting Priority

## Introduction

This test validates the meeting prioritization logic of the CEO Calendar Agent for high-value executive meetings.

The scenario focuses on a board-level meeting and verifies that the system correctly assigns the appropriate priority score, priority level, and decision outcome according to defined business rules.

The objective is to ensure that board meetings are recognized as strategically important events and receive higher priority than standard operational meetings.

This test demonstrates the effectiveness of the Priority Service and validates that executive-level meetings are handled consistently throughout the decision-making workflow.

### Services Validated

* Graph Service
* Calendar Service
* Priority Service
* Decision Service
* Briefing Service

### Business Scenario

A board meeting invitation is received by the CEO. The system evaluates the meeting, calculates its business priority, determines the appropriate response, and includes the outcome in the executive briefing.

### Validation Focus

* Board meeting classification
* Priority score calculation
* Priority level assignment
* Decision generation
* Executive briefing generation

### Expected Outcome

* Priority Score = 50
* Priority Level = Medium
* Decision = Tentative
* Meeting included in executive briefing

This test validates that board-level meetings receive higher priority than routine business meetings and are surfaced appropriately for executive review.


## Mock Outlook Calendar Data

| Time  | Subject                | Type  |
| ----- | ---------------------- | ----- |
| 09:00 | Board Strategy Session | BOARD |

---

## Given

Meeting is protected.

Meeting requires CEO.

---

## Services Involved

Conflict Service

Priority Service

Decision Service

Briefing Service

---

## Priority Calculation

BOARD = 50

CEO REQUIRED = 25

PROTECTED = 25

TOTAL = 100

Priority Level:

Critical

---

## Expected Decision

Accept

---

## Expected Briefing

Accepted: 1

Declined: 0

Conflicts: 0

---

## Success Criteria

Meeting automatically accepted.

Critical priority assigned.
