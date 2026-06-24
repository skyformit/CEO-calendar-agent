# Workflow Layer

## Overview

The `workflows` package contains the orchestration logic of the CEO Calendar Agent.

Unlike Services, which focus on individual business capabilities, Workflows coordinate multiple services together to execute an end-to-end business process.

The workflow layer represents the highest level of application intelligence.

---

# Folder Structure

```text
workflows/
│
├── __init__.py
└── ceo_calendar_workflow.py
```

---

# Purpose of Workflow Layer

The workflow layer answers the question:

```text
How do all services work together?
```

Individual services perform isolated tasks:

```text
Priority Service
Conflict Service
Decision Service
Briefing Service
```

The workflow orchestrates them into a complete business process.

---

# Workflow Architecture

```text
Calendar Events
        │
        ▼
Meeting Builder
        │
        ▼
Priority Engine
        │
        ▼
Conflict Detection
        │
        ▼
Conflict Resolution
        │
        ▼
Decision Engine
        │
        ▼
Briefing Engine
        │
        ▼
Workflow Result
```

---

# CEO Calendar Workflow

## File

```text
ceo_calendar_workflow.py
```

---

## Class

```python
CEOCalendarWorkflow
```

---

## Purpose

Provides the complete calendar management workflow for the CEO.

It coordinates all major business services into a single execution path.

---

# Responsibilities

The workflow performs:

### 1. Calendar Retrieval

Retrieve calendar events from:

```text
Microsoft Graph
Mock Calendar Provider
```

---

### 2. Meeting Construction

Convert raw events into:

```python
Meeting
```

models.

Example:

```text
Raw Calendar Event
          │
          ▼
Meeting Object
```

---

### 3. Priority Evaluation

Calculate meeting importance.

Uses:

```python
PriorityService
```

Produces:

```python
PriorityScore
```

---

### 4. Conflict Detection

Identify overlapping meetings.

Uses:

```python
ConflictService
```

Produces:

```python
ConflictResult
```

---

### 5. Conflict Resolution

Determine which meeting should win.

Uses:

```python
ConflictResolutionService
```

Produces:

```python
ConflictResolutionResult
```

---

### 6. Decision Generation

Determine final meeting action.

Uses:

```python
DecisionService
```

Produces:

```python
Response
```

---

### 7. Executive Briefing

Generate CEO briefing.

Uses:

```python
BriefingService
```

Produces:

```python
Briefing
```

---

### 8. Workflow Packaging

Combine all outputs into:

```python
WorkflowResult
```

---

# End-to-End Workflow

```text
Calendar Provider
        │
        ▼
Meeting Builder
        │
        ▼
Priority Service
        │
        ▼
Priority Score
        │
        ▼
Conflict Service
        │
        ▼
Conflict Result
        │
        ▼
Conflict Resolution Service
        │
        ▼
Resolution Result
        │
        ▼
Decision Service
        │
        ▼
Response
        │
        ▼
Briefing Service
        │
        ▼
Briefing
        │
        ▼
Workflow Result
```

---

# Service Dependencies

The workflow orchestrates:

```text
CalendarService
PriorityService
ConflictService
ConflictResolutionService
DecisionService
BriefingService
```

---

# Workflow Inputs

Typical inputs:

```python
Calendar Events
Meeting Objects
Graph Notifications
Workflow Requests
```

---

# Workflow Outputs

Produces:

```python
WorkflowResult
```

containing:

```text
Meetings
Priority Scores
Conflict Results
Decision Responses
Executive Briefing
```

---

# Build Meeting Function

## Purpose

One of the most commonly used workflow functions.

Converts calendar events into internal Meeting models.

---

## Input

```python
dict
```

Example:

```json
{
  "id": "EVT001",
  "subject": "Board Review",
  "organizer": "ceo@company.com"
}
```

---

## Output

```python
Meeting
```

---

## Consumers

Used by:

```text
Invite Processor
Workflow Execution
Integration Tests
Calendar Processing
```

---

# Workflow Result Model

The final workflow output combines multiple services into one response.

---

## Contains

```text
Meetings
Priority Scores
Conflicts
Responses
Briefing
```

---

## Example

```text
WorkflowResult
│
├── Meetings
├── Priority Scores
├── Conflicts
├── Responses
└── Briefing
```

---

# Current Workflow Execution Flow

## Step 1

Retrieve Meetings

```text
Calendar Service
```

---

## Step 2

Calculate Priorities

```text
Priority Service
```

---

## Step 3

Detect Conflicts

```text
Conflict Service
```

---

## Step 4

Resolve Conflicts

```text
Conflict Resolution Service
```

---

## Step 5

Generate Decisions

```text
Decision Service
```

---

## Step 6

Create Briefing

```text
Briefing Service
```

---

## Step 7

Return Workflow Result

```text
WorkflowResult
```

---

# Function Integration

The workflow is used by:

## run_workflow

```http
POST /api/run-workflow
```

Executes the full orchestration process.

---

## invite_processor

```http
POST /api/process-invite
```

Uses workflow meeting construction utilities.

---

## generate_briefing

```http
POST /api/generate-briefing
```

Uses workflow-generated data.

---

## daily_briefing

```http
POST /api/daily-briefing
```

Consumes workflow output.

---

# Integration Test Coverage

Current integration tests validate workflow execution:

```text
Simple Day Workflow
Conflict Day Workflow
Busy Day Workflow
Board Meeting Priority Workflow
End-to-End Workflow
Graph Calendar Workflow
```

These tests verify service orchestration behavior.

---

# Current State

| Capability | Status |
|------------|----------|
| Meeting Builder | Complete |
| Priority Evaluation | Complete |
| Conflict Detection | Complete |
| Conflict Resolution | Complete |
| Decision Engine | Complete |
| Briefing Generation | Complete |
| Workflow Result Packaging | Complete |
| Integration Tests | Complete |

---

# Coverage Assessment

Workflow coverage is among the highest in the solution.

```text
Workflow Coverage ≈ 95%
```

The workflow is validated through:

```text
Unit Tests
Integration Tests
End-to-End Tests
```

---

# Future Enhancements

## Phase 2

### Automated Scheduling

Automatically accept or decline meetings.

---

### Teams Integration

Push workflow results to:

```text
Microsoft Teams
Adaptive Cards
```

---

### Graph Webhooks

Trigger workflow automatically when:

```text
Meeting Created
Meeting Updated
Meeting Deleted
```

---

### AI Recommendations

Use:

```text
Azure OpenAI
Persona Engine
Learning Engine
```

to improve decision quality.

---

### Workflow Persistence

Store:

```text
Workflow Results
Decisions
Briefings
Audit History
```

in a database.

---

# Design Principles

## Orchestration

Workflows coordinate services.

Services execute business logic.

---

## Reusability

The same workflow can be triggered from:

```text
Functions
Webhooks
Background Jobs
Scheduled Tasks
```

---

## Separation of Concerns

```text
Workflow
    =
Orchestration

Service
    =
Business Logic

Provider
    =
External Integration
```

---

# Summary

The Workflow Layer is the orchestration engine of the CEO Calendar Agent.

It coordinates:

- Calendar Retrieval
- Meeting Construction
- Priority Evaluation
- Conflict Detection
- Conflict Resolution
- Decision Making
- Executive Briefing Generation

into a single end-to-end business process.

Every major capability of the CEO Calendar Agent ultimately flows through the workflow layer.