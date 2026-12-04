# Framework Architecture

## 1. Overview

The Reusable API Test Automation Framework follows a modular, layered architecture built using Python, Pytest and Requests.

The architecture separates configuration, API communication, test data, test execution, validation and reporting. This improves maintainability, reusability and scalability.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[Test Execution - Pytest] --> B[Test Suites]
    B --> C[Reusable Fixtures]
    B --> D[Test Data]
    B --> E[Assertions and Schema Validation]
    C --> F[API Clients]
    F --> G[Base API Client]
    G --> H[Requests Session]
    H --> I[REST API - JSONPlaceholder]
    I --> H
    H --> G
    G --> B
    E --> B
    A --> J[HTML Test Report]
    G --> K[Logging]
    L[Environment Configuration] --> G
    L --> F
```

## 3. Architecture Components

### 3.1 Configuration Layer

Location: `config/`

Responsibilities:
- Maintain environment-specific configuration.
- Load configuration from environment variables.
- Manage API base URL and request timeout.
- Configure SSL verification and logging levels.
- Prevent hardcoding environment-specific values.

Files:
- `environments.py`
- `settings.py`

### 3.2 API Client Layer

Location: `clients/`

Responsibilities:
- Centralize HTTP communication.
- Provide reusable GET, POST, PUT, PATCH and DELETE methods.
- Manage request headers and timeouts.
- Handle HTTP request exceptions.
- Avoid logging sensitive authentication information.

Files:
- `base_client.py`
- `posts_client.py`
- `auth_client.py`

`BaseAPIClient` provides common HTTP functionality, while resource-specific clients expose endpoint-level operations.

### 3.3 Fixture Layer

Location: `fixtures/`

Responsibilities:
- Create reusable API client instances.
- Manage test setup and teardown.
- Provide token manager and authentication header fixtures.
- Reduce duplicate initialization logic across tests.

File:
- `api_fixtures.py`

### 3.4 Test Data Layer

Location: `test_data/`

Responsibilities:
- Maintain reusable request payloads.
- Separate test data from test logic.
- Support valid, invalid, empty and partial payload scenarios.

File:
- `posts_data.py`

### 3.5 Schema Validation Layer

Location: `schemas/`

Responsibilities:
- Maintain JSON response schemas.
- Validate mandatory response fields.
- Validate data types and JSON structure.
- Detect unexpected API response contract changes.

File:
- `post_schema.json`

### 3.6 Utility Layer

Location: `utils/`

Responsibilities:
- Provide reusable response assertions.
- Centralize logging configuration.
- Validate JSON schemas.
- Manage authentication tokens.

Files:
- `assertions.py`
- `logger.py`
- `schema_validator.py`
- `token_manager.py`

### 3.7 Test Execution Layer

Location: `tests/`

Responsibilities:
- Execute positive, negative and boundary tests.
- Validate CRUD operations.
- Test authentication and authorization request handling.
- Validate payload and response schemas.
- Verify rate-limit response handling.

Pytest provides test discovery, fixtures, parametrization and execution.

### 3.8 Reporting Layer

Location: `reports/`

Responsibilities:
- Store generated HTML execution reports.
- Provide test execution summaries.
- Support failure analysis and test evidence.

The framework uses `pytest-html` to generate self-contained reports.

## 4. Request Execution Flow

1. Pytest discovers and executes the test.
2. The test receives the required fixtures.
3. Test data is loaded from the test data module.
4. The resource-specific API client invokes the base client.
5. The base client sends the HTTP request using Requests.
6. The API returns an HTTP response.
7. Assertions and schema validators validate the response.
8. Pytest records the result.
9. The HTML reporting plugin generates execution evidence.

## 5. Design Principles

- **Separation of concerns:** Configuration, communication, data and test logic remain independent.
- **Reusability:** Common HTTP operations and assertions are implemented once.
- **Maintainability:** Resource-specific clients and test modules are separated.
- **Scalability:** New API resources can be introduced without rewriting the base client.
- **Configuration management:** Environment-specific values are externalized.
- **Security awareness:** Secrets are excluded from version control and logs.
- **Test independence:** Tests should not depend on execution order or persistent state.

## 6. Architectural Limitations

- The current implementation uses JSONPlaceholder as its sample API.
- JSONPlaceholder simulates write operations without persistent data changes.
- Authentication, authorization, rate-limit and payload-validation error responses are tested using mocks.
- A controlled API backend is required to validate actual security enforcement and server-side rate limiting.

## 7. Future Enhancements

- Add support for additional API resources.
- Introduce Allure reporting.
- Integrate GitHub Actions CI/CD.
- Add contract testing.
- Add controlled integration environments.
- Introduce parallel execution and performance-oriented checks.