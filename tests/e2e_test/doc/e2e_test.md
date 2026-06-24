# CEO Calendar Agent - End-to-End Test Suite

## Objective

Validate complete workflow execution from calendar event retrieval through executive briefing generation.

The E2E suite verifies service integration, workflow orchestration, and business rule execution.

---

# E2E001 - Normal Executive Day

## Scenario

Standard calendar day with no conflicts.

### Input

| Subject           | Type       |
| ----------------- | ---------- |
| Board Meeting     | BOARD      |
| Leadership Review | LEADERSHIP |
| Vendor Review     | VENDOR     |

### Validation

* Meetings created successfully
* No conflicts detected
* Priorities calculated
* Decisions generated
* Briefing generated

### Expected Result

| Meeting           | Score | Action  |
| ----------------- | ----- | ------- |
| Board Meeting     | 50    | Review  |
| Leadership Review | 40    | Decline |
| Vendor Review     | 10    | Decline |

---

# E2E002 - Conflict Day

## Scenario

Two meetings overlap.

### Input

| Subject             | Type       | Time  |
| ------------------- | ---------- | ----- |
| Customer Escalation | CUSTOMER   | 10:00 |
| Leadership Review   | LEADERSHIP | 10:00 |

### Validation

* Conflict detected
* Priority comparison executed
* Winner selected
* Loser declined

### Expected Result

Leadership Review wins conflict.

---

# E2E003 - CEO Mandatory Meeting

## Scenario

Meeting requires CEO attendance.

### Validation

* CEO bonus applied
* Priority increased
* Decision updated accordingly

---

# E2E004 - Protected Meeting

## Scenario

Protected commitment exists.

### Validation

* Protected weight applied
* Priority increased
* Protected status reflected

---

# E2E005 - External Attendees

## Scenario

Meeting includes external participants.

### Validation

* External attendee score applied
* Reason generated correctly

---

# E2E006 - Busy CEO Day

## Scenario

10+ meetings scheduled.

### Validation

* Workflow processes all meetings
* No exceptions thrown
* Briefing generated

---

# E2E007 - Empty Calendar

## Scenario

No meetings returned.

### Validation

* Workflow completes successfully
* Briefing generated
* Meeting count = 0

---

# E2E008 - Invalid Event Handling

## Scenario

Malformed calendar event returned.

### Validation

* Invalid event skipped
* Workflow continues
* Valid meetings processed

---

## Exit Criteria

* All E2E tests pass
* No workflow exceptions
* Briefing generated in every scenario
* WorkflowResult populated correctly
