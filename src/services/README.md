# Services Layer

## Overview

The `services` package contains the core business logic of the CEO Calendar Agent.

Services act as the orchestration layer between:

- Functions
- Models
- Providers
- Workflows

Services contain the application intelligence and business rules while remaining independent from Azure Functions, Microsoft Graph, or any specific provider implementation.

---

# Folder Structure

```text
services/
│
├── __init__.py
│
├── briefing_services.py
├── calendar_notification_service.py
├── calendar_service.py
├── conflict_resolution_services.py
├── conflict_services.py
├── decision_services.py
├── graph_services.py
├── learning_service.py
├── notification_services.py
├── openai_services.py
├── persona_service.py
├── priority_services.py
├── scheduler_service.py
├── subscription_service.py
└── teams_service.py
```

---

# Service Architecture

```text
Function
    │
    ▼
Service
    │
    ▼
Provider
    │
    ▼
External System
```

Example:

```text
process-invite
      │
      ▼
PriorityService
      │
      ▼
PriorityScore
```

---

# Why Services Exist

Without services:

```text
Function
    │
    ▼
Microsoft Graph
```

Business logic becomes duplicated and difficult to test.

With services:

```text
Function
    │
    ▼
Service
    │
    ▼
Provider
```

Benefits:

- Separation of concerns
- Reusability
- Testability
- Maintainability

---

# Service Lifecycle

```text
Request
   │
   ▼
Function
   │
   ▼
Service
   │
   ▼
Provider
   │
   ▼
Response
```

---

# 1. calendar_service.py

## Class

```python
CalendarService
```

## Purpose

Provides calendar access abstraction.

Retrieves meeting data from calendar providers.

---

## Responsibilities

Retrieve:

```text
Today's Meetings
Upcoming Meetings
Specific Events
Calendar Information
```

---

## Uses

```text
CalendarProvider
GraphCalendarProvider
MockCalendarProvider
```

---

## Consumed By

```text
Workflow Engine
Invite Processor
Briefing Service
```

---

# 2. priority_services.py

## Class

```python
PriorityService
```

## Purpose

Calculates meeting importance.

This service determines how valuable a meeting is to the CEO.

---

## Input

```python
Meeting
```

---

## Output

```python
PriorityScore
```

---

## Evaluates

```text
Meeting Type
CEO Requirement
External Attendees
Protected Status
Organizer
```

---

## Priority Levels

```text
Low
Medium
High
Critical
```

---

## Consumers

```text
Decision Service
Workflow Engine
```

---

# 3. conflict_services.py

## Class

```python
ConflictService
```

## Purpose

Detects scheduling conflicts.

---

## Input

```python
List[Meeting]
```

---

## Output

```python
ConflictResult
```

---

## Responsibilities

Identify:

```text
Time Overlaps
Scheduling Conflicts
Meeting Collisions
```

---

## Consumers

```text
Conflict Resolution Service
Decision Service
Workflow Engine
```

---

# 4. conflict_resolution_services.py

## Class

```python
ConflictResolutionService
```

## Purpose

Resolves meeting conflicts.

Determines which meeting should win.

---

## Input

```python
ConflictResult
PriorityScore
```

---

## Output

```python
ConflictResolutionResult
```

---

## Responsibilities

Determine:

```text
Winning Meeting
Losing Meeting
Resolution Reason
```

---

## Consumers

```text
Decision Service
Workflow Engine
```

---

# 5. decision_services.py

## Class

```python
DecisionService
```

## Purpose

Final decision engine of the system.

Determines:

```text
Accept
Tentative
Decline
Review
```

---

## Input

```python
Meeting
PriorityScore
ConflictResult
ConflictResolutionResult
```

---

## Output

```python
Response
```

---

## Decision Hierarchy

### Protected Meetings

```text
Always Accept
```

---

### CEO Required Meetings

```text
High Score → Accept
Lower Score → Tentative
```

---

### Conflict Resolution

```text
Winner → Review
Loser → Decline
```

---

### Board Meetings

```text
Review
```

---

### Priority Evaluation

```text
>=75 → Accept
>=50 → Tentative
<50 → Decline
```

---

## Consumers

```text
Invite Processor
Workflow Engine
Scheduler
```

---

# 6. briefing_services.py

## Class

```python
BriefingService
```

## Purpose

Generates executive daily briefings.

---

## Input

```python
Meetings
Responses
Conflicts
```

---

## Output

```python
Briefing
```

---

## Responsibilities

Create:

```text
Executive Summary
Recommendations
Conflict Summary
Meeting Statistics
```

---

## Consumers

```text
Daily Briefing
Teams Service
Workflow Engine
```

---

# 7. scheduler_service.py

## Class

```python
SchedulerService
```

## Purpose

Executes scheduling decisions.

---

## Actions

```text
Accept Invite
Decline Invite
Tentative Invite
Cancel Event
```

---

## Uses

```text
SchedulerProvider
```

---

## Consumers

```text
Scheduler Functions
Workflow Engine
```

---

# 8. persona_service.py

## Class

```python
PersonaService
```

## Purpose

Manages CEO behavior modeling.

---

## Responsibilities

Track:

```text
Feedback
Preferences
Persona Score
Learning Progress
```

---

## Uses

```text
PersonaProvider
```

---

## Consumers

```text
Persona Functions
Learning Service
Decision Engine
```

---

# 9. learning_service.py

## Class

```python
LearningService
```

## Purpose

Manages AI learning lifecycle.

---

## Responsibilities

Track:

```text
Training Runs
Confidence
Accuracy
Insights
Overrides
```

---

## Uses

```text
LearningProvider
```

---

## Consumers

```text
Learning Functions
Workflow Engine
Persona Service
```

---

# 10. graph_services.py

## Class

```python
GraphService
```

## Purpose

Microsoft Graph integration service.

---

## Responsibilities

Authenticate:

```text
Azure AD
Microsoft Graph
```

---

## Retrieve

```text
Users
Calendar Events
Subscriptions
```

---

## Future Responsibilities

```text
Teams Messages
Adaptive Cards
Webhook Management
```

---

## Consumers

```text
Graph Providers
Teams Providers
Calendar Services
```

---

# 11. teams_service.py

## Class

```python
TeamsService
```

## Purpose

Teams communication layer.

---

## Responsibilities

Send:

```text
Briefings
Decision Cards
Notifications
```

---

## Uses

```text
TeamsProvider
```

---

## Current State

```text
Mock Provider
```

---

## Future State

```text
GraphTeamsProvider
```

---

# 12. subscription_service.py

## Class

```python
SubscriptionService
```

## Purpose

Manages Microsoft Graph subscriptions.

---

## Responsibilities

Create:

```text
Webhook Subscriptions
Calendar Notifications
```

---

## Consumers

```text
Graph Simulation
Webhook Handlers
```

---

# 13. calendar_notification_service.py

## Class

```python
CalendarNotificationService
```

## Purpose

Processes calendar change notifications.

---

## Responsibilities

Handle:

```text
Created Events
Updated Events
Deleted Events
```

---

## Future Use

```text
Graph Webhooks
Real-Time Processing
```

---

# 14. notification_services.py

## Class

```python
NotificationService
```

## Purpose

Central notification engine.

---

## Responsibilities

Deliver:

```text
Alerts
Notifications
Messages
Warnings
```

---

## Future Integrations

```text
Teams
Email
SMS
Push Notifications
```

---

# 15. openai_services.py

## Class

```python
OpenAIService
```

## Purpose

Azure OpenAI integration layer.

---

## Responsibilities

Generate:

```text
Executive Summaries
Recommendations
Insights
AI Responses
```

---

## Uses

```text
Azure OpenAI
GPT Models
```

---

## Consumers

```text
Briefing Service
Learning Engine
Future AI Features
```

---

# Service Dependency Map

```text
Calendar Service
       │
       ▼
Meeting
       │
       ▼
Priority Service
       │
       ▼
PriorityScore
       │
       ▼
Conflict Service
       │
       ▼
ConflictResult
       │
       ▼
Conflict Resolution Service
       │
       ▼
ConflictResolutionResult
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
```

---

# Function-to-Service Mapping

| Function | Service |
|-----------|-----------|
| health | N/A |
| process-invite | Priority + Conflict + Decision |
| generate-briefing | Briefing |
| daily-briefing | Briefing |
| scheduler | Scheduler |
| learning | Learning |
| persona | Persona |
| teams | Teams |
| graph-simulation | Graph + Subscription |
| run-workflow | All Core Services |

---

# Current Coverage Assessment

| Service | Coverage |
|----------|-----------|
| Graph Service | 100% |
| Priority Service | 100% |
| Notification Service | 100% |
| Conflict Resolution Service | 100% |
| OpenAI Service | 97% |
| Briefing Service | 97% |
| Calendar Service | 96% |
| Decision Service | 96% |
| Scheduler Service | 96% |
| Workflow Integration | 95% |

Overall Service Layer Coverage:

```text
95%+
```

---

# Design Principles

## Single Responsibility

Each service owns one business capability.

---

## Dependency Injection

Services receive dependencies from:

```python
ServiceContainer
```

---

## Testability

Services can be tested independently from:

```text
Azure
Microsoft Graph
Teams
External APIs
```

---

## Reusability

Services are shared across:

```text
Functions
Workflows
Future APIs
```

---

# Future Enhancements

## Phase 2

### Real Graph Integration

Replace simulations.

---

### Teams Adaptive Cards

Production Teams support.

---

### Persistent Learning

Store learning history.

---

### Persona Intelligence

Advanced preference modeling.

---

### AI Scheduling

Automatic meeting optimization.

---

# Summary

The Services Layer contains the intelligence of the CEO Calendar Agent.

It is responsible for:

- Priority calculation
- Conflict detection
- Conflict resolution
- Decision making
- Briefing generation
- Learning
- Persona management
- Scheduling
- Graph integration

Every business decision in the application passes through the Services Layer.