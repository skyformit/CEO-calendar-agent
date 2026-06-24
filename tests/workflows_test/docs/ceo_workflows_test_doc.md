# CEO Calendar Agent - Workflow Test Suite

## Overview

The Workflow Test Suite validates the complete CEO Calendar Agent workflow from calendar retrieval through executive briefing generation.

The objective is to ensure that all business services work together correctly and produce expected outcomes under realistic executive scheduling scenarios.

The workflow under test is:

```text
Calendar Provider
        ↓
Meeting Builder
        ↓
Conflict Service
        ↓
Priority Service
        ↓
Conflict Resolution Service
        ↓
Decision Service
        ↓
Briefing Service
        ↓
Workflow Result
```

---

# Test Coverage Summary

| Test Case           | Scenario                        | Purpose                                    |
| ------------------- | ------------------------------- | ------------------------------------------ |
| TC001               | Simple Day Workflow             | Validate normal meeting processing         |
| TC002               | Conflict Day Workflow           | Validate conflict detection and resolution |
| TC003               | CEO Busy Day Workflow           | Validate high-volume meeting processing    |
| TC004               | Board Meeting Priority Workflow | Validate executive priority rules          |
| Workflow Smoke Test | End-to-End Workflow             | Validate complete workflow execution       |

---

# TC001 - Simple Day Workflow

## Objective

Validate normal calendar processing without conflicts.

---

## Input Calendar Data

| Time  | Subject           | Type       |
| ----- | ----------------- | ---------- |
| 09:00 | Board Meeting     | BOARD      |
| 11:00 | Leadership Review | LEADERSHIP |
| 14:00 | Vendor Review     | VENDOR     |

---

## Workflow Processing

### Conflict Service

No overlaps detected.

```text
Conflicts = 0
```

### Priority Service

```text
Board Meeting      = 50
Leadership Review  = 40
Vendor Review      = 10
```

### Decision Service

```text
Board Meeting      = Review
Leadership Review  = Decline
Vendor Review      = Decline
```

### Briefing Service

```text
Total Meetings = 3
Review Required = 1
Declined = 2
Conflicts = 0
```

---

## Expected Output

```text
Board Meeting -> Review
Leadership Review -> Decline
Vendor Review -> Decline
```

---

## Success Criteria

* All meetings processed
* No conflicts detected
* Board meeting flagged for executive review
* Executive briefing generated

---

# TC002 - Conflict Day Workflow

## Objective

Validate scheduling conflict detection and resolution.

---

## Input Calendar Data

| Time  | Subject            | Type       |
| ----- | ------------------ | ---------- |
| 10:00 | Customer Review    | CUSTOMER   |
| 10:00 | Leadership Meeting | LEADERSHIP |

---

## Workflow Processing

### Conflict Service

```text
Conflict Detected = True
Reason = Schedule overlap
```

### Priority Service

```text
Customer Review = 30
Leadership Meeting = 40
```

### Conflict Resolution Service

```text
Winner = Leadership Meeting
Loser = Customer Review
```

### Decision Service

```text
Leadership Meeting = Review
Customer Review = Decline
```

### Briefing Service

```text
Total Meetings = 2
Review Required = 1
Declined = 1
Conflicts = 1
```

---

## Expected Output

```text
Leadership Wins Conflict
Customer Meeting Declined
```

---

## Success Criteria

* Conflict detected
* Priority comparison performed
* Highest-priority meeting retained
* Executive briefing generated

---

# TC003 - CEO Busy Day Workflow

## Objective

Validate processing of a heavily loaded executive calendar.

---

## Input Calendar Data

| Time  | Subject             | Type       |
| ----- | ------------------- | ---------- |
| 08:00 | Leadership Review   | LEADERSHIP |
| 09:00 | Board Meeting       | BOARD      |
| 10:00 | Customer Escalation | CUSTOMER   |
| 11:00 | Investor Call       | BOARD      |
| 14:00 | Vendor Review       | VENDOR     |
| 16:00 | Internal Sync       | INTERNAL   |

---

## Workflow Processing

### Conflict Service

```text
Conflicts = 0
```

### Priority Service

```text
Board Meeting = 50
Investor Call = 50
Leadership Review = 40
Customer Escalation = 30
Vendor Review = 10
Internal Sync = 5
```

### Decision Service

```text
Board Meeting = Review
Investor Call = Review
Leadership Review = Decline
Customer Escalation = Decline
Vendor Review = Decline
Internal Sync = Decline
```

### Briefing Service

```text
Total Meetings = 6
Review Required = 2
Declined = 4
Conflicts = 0
```

---

## Expected Output

```text
2 Executive Reviews
4 Declined Meetings
```

---

## Success Criteria

* All meetings processed
* No workflow failures
* Executive briefing generated
* Priority scores correctly assigned

---

# TC004 - Board Meeting Priority Workflow

## Objective

Validate board-level meeting prioritization.

---

## Input Calendar Data

| Time  | Subject                | Type  |
| ----- | ---------------------- | ----- |
| 09:00 | Board Strategy Session | BOARD |

---

## Workflow Processing

### Priority Service

```text
Meeting Type = 50
```

### Decision Service

Board meetings require executive review.

```text
Action = Review
```

### Briefing Service

```text
Total Meetings = 1
Review Required = 1
Conflicts = 0
```

---

## Expected Output

```text
Priority Score = 50
Priority Level = Medium
Action = Review
```

---

## Success Criteria

* Board meeting correctly identified
* Executive review triggered
* Briefing generated

---

# Workflow Smoke Test

## Objective

Validate complete workflow execution using MockCalendarProvider.

---

## Data Source

```text
MockCalendarProvider
```

---

## Services Executed

```text
Conflict Service
Priority Service
Conflict Resolution Service
Decision Service
Briefing Service
```

---

## Validations

```text
WorkflowResult Created
Meetings Populated
Priorities Populated
Responses Generated
Briefing Generated
```

---

## Success Criteria

```text
Workflow Executes Successfully
No Exceptions Raised
Valid WorkflowResult Returned
```

---

# Overall Expected Workflow Outcome

The CEO Calendar Agent must:

1. Retrieve calendar events.
2. Detect scheduling conflicts.
3. Calculate meeting priorities.
4. Resolve conflicts using priority ranking.
5. Generate executive decisions.
6. Produce an executive briefing.
7. Return a complete workflow result.

The workflow test suite ensures the system behaves consistently across normal, conflict-heavy, executive-load, and board-priority scenarios.
