# CEO Calendar Agent - Business Rules Summary

## Purpose

The CEO Calendar Agent helps prioritize meetings, detect scheduling conflicts, and recommend actions for the CEO's calendar.

---

## Priority Scoring

Each meeting receives a score based on business importance.

| Rule               | Score |
| ------------------ | ----- |
| Board Meeting      | +50   |
| Leadership Meeting | +40   |
| Customer Meeting   | +30   |
| Vendor Meeting     | +10   |
| Internal Meeting   | +5    |
| CEO Required       | +25   |
| Protected Meeting  | +25   |
| Recurring Meeting  | +10   |
| External Attendees | +5    |

Maximum Score = 100

---

## Priority Levels

| Score    | Priority |
| -------- | -------- |
| 90 - 100 | Critical |
| 75 - 89  | High     |
| 50 - 74  | Medium   |
| Below 50 | Low      |

---

## Conflict Handling

When meetings overlap:

1. A conflict is detected.
2. Priority scores are compared.
3. The highest-priority meeting is retained.
4. Lower-priority meetings are declined.

Example:

```text
Leadership Meeting = 40
Customer Meeting   = 30

Result:
Leadership Wins
Customer Declined
```

---

## Decision Rules

| Scenario                  | Action  |
| ------------------------- | ------- |
| Protected Meeting         | Accept  |
| CEO Required + Score ≥ 75 | Accept  |
| Board Meeting             | Review  |
| Conflict Winner           | Review  |
| Score ≥ 90                | Accept  |
| Score 50-89               | Review  |
| Score < 50                | Decline |


---

## Executive Briefing

At the end of processing, the system generates a briefing containing:

* Total Meetings
* Accepted Meetings
* Review Required Meetings
* Declined Meetings
* Conflict Count
* Recommendations

---

## Validated Scenarios

| Test Case | Scenario                |
| --------- | ----------------------- |
| TC001     | Simple Day              |
| TC002     | Conflict Day            |
| TC003     | CEO Busy Day            |
| TC004     | Protected Board Meeting |
| TC005     | CEO Mandatory Meeting   |

All scenarios have been successfully tested end-to-end through the workflow engine.

---

## Current Outcome

The solution can:

✓ Prioritize meetings

✓ Detect scheduling conflicts

✓ Resolve overlapping meetings

✓ Recommend Accept / Review / Decline actions

✓ Generate executive briefings

✓ Support future Microsoft Graph and AI integrations

# Example Scoring & Decision Scenarios

## Example Priority Calculations

| Meeting                                | Base Score | CEO Required | Protected | Recurring | External Attendees | Final Score | Priority Level |
| -------------------------------------- | ---------- | ------------ | --------- | --------- | ------------------ | ----------- | -------------- |
| Internal Sync                          | 5          | 0            | 0         | 0         | 0                  | 5           | Low            |
| Vendor Review                          | 10         | 0            | 0         | 0         | 0                  | 10          | Low            |
| Customer Escalation                    | 30         | 0            | 0         | 0         | 0                  | 30          | Low            |
| Leadership Review                      | 40         | 0            | 0         | 0         | 0                  | 40          | Low            |
| Board Meeting                          | 50         | 0            | 0         | 0         | 0                  | 50          | Medium         |
| Board Meeting + External Attendees     | 50         | 0            | 0         | 0         | 5                  | 55          | Medium         |
| Leadership Meeting + CEO Required      | 40         | 25           | 0         | 0         | 0                  | 65          | Medium         |
| Board Meeting + CEO Required           | 50         | 25           | 0         | 0         | 0                  | 75          | High           |
| Protected Board Meeting                | 50         | 0            | 25        | 0         | 0                  | 75          | High           |
| Protected Board Meeting + CEO Required | 50         | 25           | 25        | 0         | 0                  | 100         | Critical       |

---

## Example Conflict Resolution

### Scenario

Two meetings are scheduled at the same time.

| Meeting            | Time          | Priority Score |
| ------------------ | ------------- | -------------- |
| Customer Review    | 10:00 - 11:00 | 30             |
| Leadership Meeting | 10:00 - 11:00 | 40             |

### Resolution Logic

1. Conflict Service detects overlap.
2. Priority Service calculates scores.
3. Conflict Resolution Service compares scores.
4. Higher-priority meeting is retained.

### Result

| Meeting            | Score | Decision |
| ------------------ | ----- | -------- |
| Leadership Meeting | 40    | Review   |
| Customer Review    | 30    | Decline  |

---

## Example Decision Matrix

| Scenario                  | Score        | Decision  |
| ------------------------- | ------------ | --------- |
| Protected Meeting         | Any          | Accept    |
| CEO Required Meeting      | 75 or higher | Accept    |
| CEO Required Meeting      | Below 75     | Tentative |
| Board Meeting             | 50           | Review    |
| Conflict Winner           | Any          | Review    |
| Critical Priority Meeting | 90 or higher | Accept    |
| Medium Priority Meeting   | 50 - 89      | Review    |
| Low Priority Meeting      | Below 50     | Decline   |

---

## Example Executive Briefing

### Input Calendar

| Meeting             | Score | Decision |
| ------------------- | ----- | -------- |
| Board Meeting       | 50    | Review   |
| Leadership Review   | 40    | Decline  |
| Customer Escalation | 30    | Decline  |
| Vendor Review       | 10    | Decline  |

### Generated Executive Summary

| Metric          | Value |
| --------------- | ----- |
| Total Meetings  | 4     |
| Accepted        | 0     |
| Tentative       | 0     |
| Review Required | 1     |
| Declined        | 3     |
| Conflicts       | 0     |

### Recommendation

```text
Manual review required for one or more meetings.
```
