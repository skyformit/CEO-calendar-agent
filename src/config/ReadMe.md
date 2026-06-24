# Configuration Layer

## Overview

The `config` package contains all application-wide configuration, dependency injection, constants, and environment settings.

This folder acts as the central configuration hub for the entire CEO Calendar Agent.

```text
config/
│
├── __init__.py
├── constants.py
├── container.py
└── settings.py
```

---

# Configuration Architecture

```text
                 Environment Variables
                           │
                           ▼
                    settings.py
                           │
                           ▼
                    constants.py
                           │
                           ▼
                    container.py
                           │
       ┌───────────────────┼───────────────────┐
       ▼                   ▼                   ▼
  Services           Providers          Functions
```

The configuration layer is loaded first when the Azure Function application starts.

Every component in the application obtains dependencies through the Service Container.

---

# 1. __init__.py

## Purpose

Marks the config folder as a Python package.

## Responsibilities

- Enables package imports
- Allows modules to be imported using:

```python
from src.config.settings import Settings
```

## Used By

Entire application.

---

# 2. settings.py

## Purpose

Loads application configuration from environment variables.

This is the single source of truth for runtime configuration.

---

## Responsibilities

### Load Environment Variables

Examples:

```python
TENANT_ID
CLIENT_ID
CLIENT_SECRET
OPENAI_API_KEY
OPENAI_ENDPOINT
```

### Store Runtime Configuration

Examples:

```python
Azure OpenAI Configuration
Microsoft Graph Configuration
Application Settings
Feature Flags
```

### Provide Typed Access

Instead of:

```python
os.getenv("CLIENT_ID")
```

components use:

```python
settings.CLIENT_ID
```

---

## Consumers

### Graph Service

```python
GraphService
```

Uses:

```text
TENANT_ID
CLIENT_ID
CLIENT_SECRET
```

---

### OpenAI Service

```python
OpenAIService
```

Uses:

```text
OPENAI_ENDPOINT
OPENAI_API_KEY
MODEL_NAME
```

---

### Notification Service

Uses Teams and Graph settings.

---

## Benefits

- Centralized configuration
- Easy environment switching
- Secure secret handling
- Production deployment friendly

---

# 3. constants.py

## Purpose

Stores application-wide constants.

Constants represent values that should not change during execution.

---

## Typical Examples

```python
MEETING_TYPES
PRIORITY_LEVELS
DEFAULT_CONFIDENCE
SCORING_WEIGHTS
```

---

## Responsibilities

### Avoid Hardcoding

Instead of:

```python
if meeting_type == "BOARD":
```

Use:

```python
if meeting_type == BOARD_MEETING:
```

---

### Standardization

Ensures all modules use the same values.

---

### Reusability

Used by:

```text
Priority Service
Decision Service
Workflow Engine
Conflict Engine
```

---

## Benefits

- Consistency
- Easier maintenance
- Reduced bugs

---

# 4. container.py

## Purpose

Implements Dependency Injection.

This is the most important configuration component.

---

## Responsibilities

### Create Services

Examples:

```python
get_graph_service()

get_calendar_service()

get_priority_service()

get_decision_service()

get_learning_service()

get_persona_service()

get_scheduler_service()

get_teams_service()
```

---

### Create Providers

Examples:

```python
MockGraphProvider

MockTeamsProvider

MockLearningProvider

MockPersonaProvider

MockSchedulerProvider
```

---

### Singleton Management

The container ensures services are created only once.

Example:

```python
if "graph_service" not in cls._instances:
    cls._instances["graph_service"] = GraphService()
```

Benefits:

```text
Single instance
Reduced memory usage
Consistent state
Faster execution
```

---

### Dependency Wiring

Container connects:

```text
Provider
    ↓
Service
    ↓
Function Endpoint
```

Example:

```text
GraphTeamsProvider
        ↓
TeamsService
        ↓
send-briefing endpoint
```

---

## Consumers

Every Azure Function endpoint.

Examples:

### Invite Processor

```python
priority_service =
    ServiceContainer.get_priority_service()
```

---

### Scheduler Functions

```python
scheduler_service =
    ServiceContainer.get_scheduler_service()
```

---

### Persona Functions

```python
persona_service =
    ServiceContainer.get_persona_service()
```

---

### Learning Functions

```python
learning_service =
    ServiceContainer.get_learning_service()
```

---

### Teams Functions

```python
teams_service =
    ServiceContainer.get_teams_service()
```

---

## Dependency Flow

```text
Azure Function
       │
       ▼
ServiceContainer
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
DecisionService
      │
      ▼
Response
```

---

# Configuration Lifecycle

## Application Startup

```text
Function App Starts
        │
        ▼
settings.py loads environment
        │
        ▼
constants.py initialized
        │
        ▼
container.py ready
```

---

## Runtime

```text
HTTP Request
      │
      ▼
Function Endpoint
      │
      ▼
Container
      │
      ▼
Service
      │
      ▼
Provider
      │
      ▼
Result
```

---

# Design Principles

The configuration layer follows:

## Single Responsibility Principle

Each module has one responsibility.

| Module | Responsibility |
|----------|----------------|
| settings.py | Environment configuration |
| constants.py | Static constants |
| container.py | Dependency injection |
| __init__.py | Package initialization |

---

## Dependency Injection

Services never instantiate dependencies directly.

Bad:

```python
service = GraphService()
```

Good:

```python
service =
    ServiceContainer
    .get_graph_service()
```

---

## Centralized Configuration

All configuration is stored in one place.

Benefits:

- Easier maintenance
- Easier testing
- Easier deployment
- Better security

---

# Current State

| Component | Status |
|------------|---------|
| settings.py | Complete |
| constants.py | Complete |
| container.py | Complete |
| Dependency Injection | Complete |
| Singleton Pattern | Complete |
| Mock Providers | Complete |
| Graph Providers | Partial |
| Teams Integration | Partial |

---

# Future Enhancements

## Phase 2

### Azure Key Vault

Replace environment secrets with:

```text
Azure Key Vault
```

---

### Configuration Profiles

Support:

```text
Development
Testing
Staging
Production
```

---

### Provider Factory Pattern

Automatically select:

```text
Mock Provider
Graph Provider
```

based on environment.

---

### Telemetry

Inject:

```text
Application Insights
OpenTelemetry
```

through container services.

---

# Summary

The `config` package provides the foundation of the CEO Calendar Agent.

It is responsible for:

- Loading settings
- Managing constants
- Creating services
- Wiring dependencies
- Managing application lifecycle

Every major component in the application depends on the configuration layer.