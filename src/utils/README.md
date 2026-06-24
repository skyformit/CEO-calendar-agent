# Utilities Layer

## Overview

The `utils` package contains reusable helper functions and common utilities used throughout the CEO Calendar Agent.

Utilities provide generic functionality that does not belong to a specific business domain.

They are designed to:

- Reduce code duplication
- Improve maintainability
- Standardize common operations
- Support services and functions

---

# Folder Structure

```text
utils/
│
├── datetime_utils.py
├── helpers.py
└── logger.py
```

---

# Utilities Architecture

```text
Functions
    │
    ▼
Services
    │
    ▼
Utilities
```

Utilities sit at the bottom of the application stack and can be used by any component.

---

# Why Utilities Exist

Without utilities:

```python
datetime.strptime(...)
```

would be repeated throughout the application.

Without a centralized logger:

```python
logging.getLogger(...)
```

would be duplicated in every file.

Utilities centralize these common operations.

---

# 1. datetime_utils.py

## Purpose

Provides reusable date and time operations.

Calendar applications rely heavily on time calculations.

This utility ensures all date processing follows a consistent approach.

---

## Responsibilities

### Parse Dates

Convert:

```text
2026-06-15T10:00:00
```

into:

```python
datetime
```

objects.

---

### Format Dates

Convert:

```python
datetime
```

into:

```text
ISO Format
Human Readable Format
```

---

### Calculate Durations

Example:

```text
Meeting Start
Meeting End
```

Determine:

```text
Duration
Overlap
Remaining Time
```

---

### Time Comparisons

Used for:

```text
Conflict Detection
Scheduling
Meeting Validation
```

---

## Consumers

### Conflict Service

Used to calculate:

```text
Meeting Overlap
Conflict Duration
```

---

### Calendar Service

Used for:

```text
Date Conversion
Calendar Processing
```

---

### Workflow Engine

Used for:

```text
Meeting Timeline Processing
```

---

## Example Flow

```text
Calendar Event
        │
        ▼
datetime_utils
        │
        ▼
Meeting Object
```

---

# 2. helpers.py

## Purpose

Contains general-purpose helper functions used throughout the application.

These functions typically support:

- Data transformation
- Validation
- Formatting
- Common operations

---

## Responsibilities

### Data Manipulation

Convert:

```text
Raw Data
```

into:

```text
Business-Friendly Data
```

---

### Validation Helpers

Verify:

```text
Required Fields
Input Structure
Business Rules
```

---

### String Utilities

Handle:

```text
Formatting
Normalization
Sanitization
```

---

### Generic Reusable Logic

Examples:

```text
Dictionary Utilities
Collection Helpers
Conversion Functions
```

---

## Consumers

Potentially used by:

```text
Functions
Services
Providers
Workflows
```

---

## Benefits

Instead of duplicating code:

```python
for item in ...
```

or:

```python
if key not in ...
```

the logic is centralized.

---

# 3. logger.py

## Purpose

Provides centralized application logging.

This is one of the most important utility components.

Every service and function uses the logger.

---

## Responsibilities

### Create Application Loggers

Example:

```python
logger =
    ServiceContainer
    .get_logger(
        __name__
    )
```

---

### Standardize Log Format

Ensures every log follows a consistent structure.

Example:

```json
{
  "timestamp": "...",
  "level": "INFO",
  "message": "Processing invite"
}
```

---

### Support Structured Logging

Benefits:

```text
Azure Monitor
Application Insights
Log Analytics
```

---

### Exception Logging

Example:

```python
logger.exception(
    "Failed to process invite"
)
```

Captures:

```text
Message
Stack Trace
Exception Details
```

---

## Consumers

### Functions

```text
invite_processor
scheduler
persona
learning
teams
workflow
```

---

### Services

```text
DecisionService
PriorityService
GraphService
SchedulerService
```

---

### Providers

```text
Graph Provider
Teams Provider
Learning Provider
```

---

## Logging Flow

```text
Application Event
        │
        ▼
Logger Utility
        │
        ▼
Structured Log Entry
        │
        ▼
Console / Azure Monitor
```

---

# Utility Dependency Flow

```text
Functions
      │
      ▼
Services
      │
      ▼
Utilities
```

Example:

```text
process-invite
      │
      ▼
DecisionService
      │
      ▼
datetime_utils
      │
      ▼
logger
```

---

# Current Usage Matrix

| Utility | Functions | Services | Providers |
|----------|-----------|-----------|-----------|
| datetime_utils | ✓ | ✓ | ✓ |
| helpers | ✓ | ✓ | ✓ |
| logger | ✓ | ✓ | ✓ |

---

# Design Principles

## Reusability

Utilities are shared across the entire application.

---

## Stateless Design

Utilities should not maintain business state.

Example:

Good:

```python
format_date()
```

Bad:

```python
store_meeting()
```

---

## Generic Responsibility

Utilities should solve generic problems.

Business logic belongs in:

```text
Services
```

not:

```text
Utilities
```

---

# Current State

| Utility | Status |
|----------|----------|
| datetime_utils | Complete |
| helpers | Complete |
| logger | Complete |
| Structured Logging | Complete |
| Azure Compatible Logging | Complete |

---

# Future Enhancements

## Phase 2

### Timezone Support

Support:

```text
UTC
Local Time
Regional Calendars
```

---

### Advanced Logging

Integrate:

```text
Application Insights
OpenTelemetry
Distributed Tracing
```

---

### Correlation IDs

Track requests across services.

Example:

```text
Request
    │
    ▼
Correlation ID
    │
    ▼
All Logs
```

---

### Audit Logging

Support:

```text
Meeting Decisions
Scheduler Actions
Persona Changes
```

---

# Best Practices

## Use Logger Everywhere

Preferred:

```python
logger.info(
    "Meeting processed"
)
```

Avoid:

```python
print(
    "Meeting processed"
)
```

---

## Keep Utilities Generic

Good:

```python
parse_datetime()
```

Bad:

```python
accept_board_meeting()
```

Business logic belongs in services.

---

# Summary

The Utilities Layer provides shared functionality used across the CEO Calendar Agent.

Responsibilities include:

- Date and time processing
- Helper functions
- Structured logging

The utilities layer improves:

- Consistency
- Maintainability
- Reusability
- Observability

while keeping business logic separated into the Services Layer.