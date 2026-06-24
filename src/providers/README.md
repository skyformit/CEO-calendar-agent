# Providers Layer

## Overview

The `providers` package is responsible for connecting the CEO Calendar Agent to external systems and data sources.

Providers act as adapters between the business logic and external services.

They isolate the application from implementation details such as:

- Microsoft Graph
- Outlook Calendar
- Microsoft Teams
- Learning Engines
- Persona Engines
- Scheduling Systems

---

# Folder Structure

```text
providers/
│
├── graph/
├── learning/
├── persona/
├── scheduler/
├── teams/
│
├── __init__.py
├── calendar_provider.py
├── calendar_provider_factory.py
├── graph_calendar_provider.py
└── mock_calendar_provider.py
```

---

# Provider Architecture

```text
Function
    │
    ▼
Service
    │
    ▼
Provider Interface
    │
 ┌──┴──────────────┐
 ▼                 ▼
Mock          Real Provider
Provider      Provider
```

Example:

```text
CalendarService
        │
        ▼
CalendarProvider
        │
 ┌──────┴─────────┐
 ▼                ▼
Mock         Graph Provider
```

This design allows switching providers without changing business logic.

---

# Why Providers Exist

Without providers:

```python
PriorityService()
```

would directly call:

```python
Microsoft Graph
```

creating tight coupling.

With providers:

```python
PriorityService
      │
      ▼
CalendarProvider
      │
      ▼
Graph / Mock
```

Business logic remains independent.

---

# Provider Categories

| Category | Purpose |
|-----------|-----------|
| Calendar | Calendar retrieval |
| Graph | Microsoft Graph integration |
| Teams | Microsoft Teams integration |
| Scheduler | Meeting scheduling |
| Persona | CEO preference learning |
| Learning | AI learning lifecycle |

---

# 1. calendar_provider.py

## Purpose

Defines the Calendar Provider interface.

Acts as the contract all calendar providers must implement.

---

## Responsibilities

Standardize:

```python
get_today_events()
get_event()
get_upcoming_events()
```

or similar methods.

---

## Consumers

```text
CalendarService
Workflow Engine
Invite Processor
Daily Briefing
```

---

## Benefits

Ensures all providers behave consistently.

---

# 2. graph_calendar_provider.py

## Purpose

Real Outlook / Microsoft Graph implementation.

Retrieves calendar data from Microsoft 365.

---

## Responsibilities

Connect to:

```text
Microsoft Graph
Outlook Calendar
Exchange Online
```

---

## Example Flow

```text
Graph Calendar Provider
         │
         ▼
Microsoft Graph
         │
         ▼
Calendar Events
         │
         ▼
Meeting Models
```

---

## Used By

```text
CalendarService
Workflow Engine
Briefing Engine
```

---

## Current State

Partially implemented.

Used for:

```text
Graph integration testing
```

---

## Future State

Production calendar source.

---

# 3. mock_calendar_provider.py

## Purpose

Mock implementation used for development and testing.

---

## Responsibilities

Provide:

```text
Static Meetings
Fake Calendar Data
Test Events
```

---

## Benefits

No dependency on:

```text
Microsoft Graph
Internet
Azure
```

---

## Used By

```text
Unit Tests
Integration Tests
Local Development
```

---

# 4. calendar_provider_factory.py

## Purpose

Selects which calendar provider should be used.

---

## Responsibilities

Determine:

```text
Mock Provider
Graph Provider
```

based on configuration.

---

## Example

Development:

```text
MockCalendarProvider
```

Production:

```text
GraphCalendarProvider
```

---

## Benefits

No code changes required when switching environments.

---

# Graph Providers

Folder:

```text
providers/graph/
```

---

# Purpose

Microsoft Graph integration layer.

Handles:

```text
Authentication
Calendar Access
Subscriptions
Webhooks
Teams
Users
```

---

## Responsibilities

### Authenticate

Using:

```text
Tenant ID
Client ID
Client Secret
```

---

### Retrieve Events

```text
Calendar Meetings
```

---

### Create Subscriptions

```text
Webhook Subscriptions
```

---

### Receive Notifications

```text
Graph Notifications
```

---

## Consumers

```text
GraphService
Calendar Provider
Teams Provider
```

---

# Learning Providers

Folder:

```text
providers/learning/
```

---

# Purpose

Tracks AI learning behavior.

Provides:

```text
Training
Insights
Learning Reports
Confidence Tracking
```

---

## Key Components

### learning_provider.py

Abstract interface.

Defines:

```python
train_persona()
get_learning_report()
```

---

### mock_learning_provider.py

Current implementation.

Tracks:

```text
Training Runs
Confidence
Accepted Meetings
Declined Meetings
Overrides
Accuracy
Insights
```

---

## Consumers

```text
LearningService
Learning Functions
Workflow Engine
```

---

# Persona Providers

Folder:

```text
providers/persona/
```

---

# Purpose

Models CEO behavior and preferences.

---

## Responsibilities

Track:

```text
Feedback
Preferences
Decision Patterns
Persona Score
```

---

## Components

### persona_provider.py

Interface.

---

### mock_persona_provider.py

Implementation.

Tracks:

```text
Feedback History
Confidence
Meetings Observed
```

---

## Consumers

```text
PersonaService
Decision Engine
Learning Engine
```

---

# Scheduler Providers

Folder:

```text
providers/scheduler/
```

---

# Purpose

Handles scheduling actions.

---

## Responsibilities

Execute:

```text
Accept Meeting
Decline Meeting
Tentative Meeting
Cancel Event
```

---

## Components

### scheduler_provider.py

Interface.

---

### mock_scheduler_provider.py

Current implementation.

Tracks:

```text
Accepted
Declined
Tentative
Cancelled
```

Stores:

```text
Event History
Decision Source
Timestamp
```

---

## Consumers

```text
SchedulerService
Scheduler Functions
Workflow Engine
```

---

# Teams Providers

Folder:

```text
providers/teams/
```

---

# Purpose

Handles Microsoft Teams communication.

---

## Responsibilities

Send:

```text
Briefings
Decision Cards
Messages
Notifications
```

---

## Components

### teams_provider.py

Interface.

---

### mock_teams_provider.py

Testing implementation.

Returns:

```json
{
  "status": "SENT"
}
```

---

### graph_teams_provider.py

Future production provider.

Will integrate with:

```text
Microsoft Graph
Microsoft Teams
Adaptive Cards
```

---

## Consumers

```text
TeamsService
Briefing Engine
Notification Engine
```

---

# Provider Selection Flow

```text
Function
    │
    ▼
Service
    │
    ▼
Provider Interface
    │
 ┌──┴─────────────┐
 ▼                ▼
Mock         Graph
Provider     Provider
```

Example:

```text
send-briefing
      │
      ▼
TeamsService
      │
      ▼
TeamsProvider
      │
 ┌────┴─────┐
 ▼          ▼
Mock     Graph
```

---

# Testing Strategy

Providers make testing easier.

Example:

```python
MockCalendarProvider
```

instead of:

```python
Microsoft Graph
```

Benefits:

```text
Fast Tests
Reliable Tests
No Network Dependency
Predictable Results
```

---

# Current State

| Provider | Status |
|-----------|----------|
| Calendar Interface | Complete |
| Mock Calendar | Complete |
| Graph Calendar | Partial |
| Learning | Complete |
| Persona | Complete |
| Scheduler | Complete |
| Teams Mock | Complete |
| Teams Graph | Stub |
| Graph Integration | Partial |

---

# Future Enhancements

## Phase 2

### Real Microsoft Graph

Replace mocks.

---

### Teams Adaptive Cards

Production Teams integration.

---

### Persistent Learning

Store learning data.

---

### Persona Storage

Store CEO preferences.

---

### Scheduler Storage

Persist meeting actions.

---

### Provider Factory Expansion

Support:

```text
Development
Testing
Staging
Production
```

---

# Design Principles

## Dependency Inversion

Services depend on:

```text
Interfaces
```

not implementations.

---

## Loose Coupling

Business logic is isolated from external systems.

---

## Testability

Providers can be mocked easily.

---

## Scalability

New providers can be added without modifying services.

---

# Summary

The Providers Layer is the integration layer of the CEO Calendar Agent.

It connects the application to:

- Microsoft Graph
- Outlook Calendar
- Teams
- Learning Engines
- Persona Engines
- Scheduling Systems

while keeping business logic clean, testable, and independent of external technologies.