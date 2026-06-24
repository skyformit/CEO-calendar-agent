# Notification Service Tests

Provides >95% code coverage for `NotificationService`.

Fully mocks:
- `GraphService`
- `OpenAIService`

Simulates:
- Graph API Timeouts
- Microsoft Exchange 500s
- Rate limits (429) via Tenacity backoff simulation
