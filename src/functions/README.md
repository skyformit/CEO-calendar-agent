# Functions Layer

## Overview

The `functions` package contains all Azure Function endpoints exposed by the CEO Calendar Agent.

These functions serve as the entry point into the application and are responsible for:

- Receiving HTTP requests
- Validating inputs
- Calling business services
- Returning responses
- Logging activity
- Triggering workflows

---

# Folder Structure

```text
functions/
│
├── daily_briefing/
├── generate_briefing/
├── graph_simulation/
├── health/
├── invite_processor/
├── learning/
├── operations/
├── persona/
├── run_workflow/
├── scheduler/
└── teams/
```

---

# Function Architecture

```text
Client Request
       │
       ▼
Azure Function Endpoint
       │
       ▼
Service Container
       │
       ▼
Business Service
       │
       ▼
Provider
       │
       ▼
Response
```

Example:

```text
POST /api/process-invite
          │
          ▼
invite_processor
          │
          ▼
PriorityService
          │
          ▼
DecisionService
          │
          ▼
JSON Response
```

---

# 1. health

## Purpose

Provides application health status.

## Endpoint

```http
GET /api/health
```

## Responsibilities

- Verify application is running
- Confirm deployment success
- Support monitoring tools
- Support load balancers

## Response

```json
{
  "status": "healthy",
  "service": "ceo-calendar-agent",
  "version": "1.0.0"
}
```

## Used By

- Azure Monitoring
- DevOps validation
- Smoke testing

---

# 2. invite_processor

## Purpose

Core Calendar Management endpoint.

Processes incoming meeting invitations and determines the appropriate action.

## Endpoint

```http
POST /api/process-invite
```

## Responsibilities

### Validate Request

Required fields:

```text
meeting_id
subject
organizer
start_time
end_time
```

### Build Meeting Object

Converts request payload into:

```python
Meeting
```

### Execute Priority Engine

Uses:

```python
PriorityService
```

### Execute Conflict Detection

Uses:

```python
ConflictService
```

### Execute Decision Engine

Uses:

```python
DecisionService
```

### Return Recommendation

Possible actions:

```text
Accept
Tentative
Decline
Review
```

## Service Dependencies

```text
PriorityService
ConflictService
DecisionService
CalendarProvider
```

---

# 3. generate_briefing

## Purpose

Generates executive calendar briefings.

## Endpoint

```http
POST /api/generate-briefing
```

## Responsibilities

- Collect meetings
- Summarize schedule
- Generate recommendations
- Build executive briefing

## Service Dependencies

```text
BriefingService
CalendarService
```

## Output

```python
Briefing
```

---

# 4. daily_briefing

## Purpose

Produces daily CEO briefing.

Typically executed through timer triggers or scheduled jobs.

## Responsibilities

- Retrieve today's meetings
- Detect conflicts
- Generate summary
- Produce recommendations

## Service Dependencies

```text
CalendarService
BriefingService
```

## Future Enhancements

- Automatic Teams delivery
- Email distribution
- Executive dashboards

---

# 5. scheduler

## Purpose

Manages meeting scheduling actions.

## Endpoints

### Accept Invite

```http
POST /api/accept-invite
```

### Decline Invite

```http
POST /api/decline-invite
```

### Tentative Invite

```http
POST /api/tentative-invite
```

### Cancel Event

```http
POST /api/cancel-event
```

### Scheduler Status

```http
GET /api/scheduler-status
```

## Responsibilities

- Track scheduling actions
- Maintain scheduling history
- Record AI decisions
- Generate scheduler reports

## Service Dependency

```text
SchedulerService
```

---

# 6. persona

## Purpose

Manages CEO persona learning feedback.

## Endpoints

### Persona Status

```http
GET /api/persona-status
```

### Persona Feedback

```http
POST /api/persona-feedback
```

### Persona Score

```http
POST /api/persona-score
```

## Responsibilities

- Capture CEO decisions
- Record overrides
- Learn preferences
- Track maturity

## Service Dependency

```text
PersonaService
```

---

# 7. learning

## Purpose

Manages AI learning lifecycle.

## Endpoints

### Train Persona

```http
POST /api/train-persona
```

### Learning Report

```http
GET /api/learning-report
```

## Responsibilities

- Simulate model training
- Track confidence
- Track learning stages
- Generate insights

## Service Dependency

```text
LearningService
```

---

# 8. teams

## Purpose

Manages Microsoft Teams integration.

## Endpoints

### Send Briefing

```http
POST /api/send-briefing
```

### Send Decision Card

```http
POST /api/send-decision-card
```

## Responsibilities

- Deliver executive briefings
- Deliver adaptive cards
- Integrate with Teams

## Service Dependency

```text
TeamsService
```

## Current State

```text
Mock Provider Active
```

## Future State

```text
Microsoft Graph Integration
```

---

# 9. graph_simulation

## Purpose

Simulates Microsoft Graph webhook behavior.

## Endpoints

### Create Subscription

```http
POST /api/create-subscription
```

### Calendar Notification

```http
POST /api/calendar-notification
```

## Responsibilities

- Simulate Graph subscriptions
- Simulate webhook events
- Support integration testing

## Future State

Replace with:

```text
Real Microsoft Graph Webhooks
```

---

# 10. operations

## Purpose

Operational and administrative functions.

## Typical Responsibilities

- Diagnostics
- Maintenance
- Operational reporting
- Administrative actions

## Consumers

- Operations team
- Support engineers
- Administrators

---

# 11. run_workflow

## Purpose

Execute complete CEO Calendar workflow.

## Endpoint

```http
POST /api/run-workflow
```

## Responsibilities

Execute:

```text
Calendar Retrieval
        │
        ▼
Conflict Detection
        │
        ▼
Priority Calculation
        │
        ▼
Decision Engine
        │
        ▼
Briefing Generation
```

## Service Dependencies

```text
CalendarService
ConflictService
PriorityService
DecisionService
BriefingService
```

---

# Request Lifecycle

## Example: Process Invite

```text
HTTP Request
      │
      ▼
process-invite
      │
      ▼
Validate Request
      │
      ▼
Build Meeting
      │
      ▼
Priority Service
      │
      ▼
Conflict Service
      │
      ▼
Decision Service
      │
      ▼
Response
```

---

# Logging Strategy

All functions use:

```python
logger = ServiceContainer.get_logger(__name__)
```

Benefits:

- Structured JSON logging
- Centralized logging
- Easier troubleshooting
- Azure Monitor compatibility

---

# Error Handling Pattern

All endpoints follow:

```python
try:
    ...
except Exception as ex:
    logger.exception(...)
```

Benefits:

- Consistent error responses
- Better diagnostics
- Production readiness

---

# Security Considerations

Current:

```text
Internal Testing Environment
```

Future:

```text
Azure AD Authentication
Role Based Access Control
API Management
Managed Identity
```

---

# Current Coverage Assessment

| Function Area | Coverage |
|---------------|----------|
| Health | High |
| Invite Processor | High |
| Scheduler | High |
| Workflow | High |
| Briefing | High |
| Teams | Medium |
| Learning | Medium |
| Persona | Medium |
| Graph Simulation | Medium |

Overall Function Layer Coverage:

```text
90%+
```

---

# Future Enhancements

## Phase 2

### Real Microsoft Graph

Replace simulation layer.

### Teams Adaptive Cards

Real card delivery.

### Outlook Integration

Accept/Decline meetings directly.

### Scheduler Persistence

Store actions in database.

### Learning Persistence

Store persona history.

### Workflow Telemetry

Application Insights integration.

---

# Summary

The Functions Layer serves as the API surface of the CEO Calendar Agent.

Responsibilities include:

- Accepting requests
- Triggering workflows
- Invoking services
- Returning responses
- Logging execution

All business logic is delegated to the Service Layer, keeping functions lightweight, maintainable, and testable.