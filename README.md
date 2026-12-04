# Reusable API Test Automation Framework

[![API Test Framework CI](https://github.com/nitishbr06/reusable-api-test-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/nitishbr06/reusable-api-test-framework/actions/workflows/tests.yml)

A modular and reusable API test automation framework built using **Python, Pytest and Requests**. This project demonstrates API automation best practices, reusable architecture, data-driven testing, response validation, authentication handling, rate-limit scenarios and HTML reporting.

## Project Overview

The framework is designed to make API testing maintainable, scalable and reusable across different endpoints and environments.

### Key Features

- Reusable HTTP client supporting GET, POST, PUT, PATCH and DELETE.
- Environment-based configuration using `.env` files.
- Centralized API request handling and timeout configuration.
- Reusable Pytest fixtures and assertions.
- Authentication and authorization request handling.
- Positive, negative and boundary test scenarios.
- Missing, empty and invalid payload scenarios.
- JSON Schema response validation.
- HTTP status code, response header and JSON content validation.
- Rate-limit handling with HTTP 429 and retry-prevention checks.
- Centralized logging.
- Self-contained HTML test reports.
- GitHub Actions CI pipeline with automated testing across Python 3.12, 3.13 and 3.14.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pytest | Test automation framework |
| Requests | HTTP client |
| JSON Schema | Response structure validation |
| python-dotenv | Environment configuration |
| pytest-html | HTML reporting |
| Git | Version control |

## Project Structure

```text
reusable-api-test-framework/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── clients/
│   ├── __init__.py
│   ├── base_client.py
│   ├── posts_client.py
│   └── auth_client.py
│
├── config/
│   ├── __init__.py
│   ├── environments.py
│   └── settings.py
│
├── docs/
│   ├── screenshots/
│   │   ├── api-test-summary.png
│   │   ├── api-test-results.png
│   │   └── api-test-metadata.png
│   ├── ARCHITECTURE.md
│   ├── TEST_STRATEGY.md
│   ├── TEST_CASES.md
│   └── ADDING_NEW_ENDPOINTS.md
│
├── fixtures/
│   ├── __init__.py
│   └── api_fixtures.py
│
├── reporting/
│   └── report.css
│
├── schemas/
│   ├── __init__.py
│   └── post_schema.json
│
├── test_data/
│   ├── __init__.py
│   └── posts_data.py
│
├── tests/
│   ├── conftest.py
│   ├── test_authentication.py
│   ├── test_authorization.py
│   ├── test_boundary.py
│   ├── test_fixtures.py
│   ├── test_negative.py
│   ├── test_payload_validation.py
│   ├── test_positive.py
│   ├── test_posts_crud.py
│   ├── test_rate_limit.py
│   ├── test_schema.py
│   └── test_utilities.py
│
├── utils/
│   ├── __init__.py
│   ├── assertions.py
│   ├── logger.py
│   ├── schema_validator.py
│   └── token_manager.py
│
├── reports/
│   └── .gitkeep
│
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```
## Documentation

| Document | Description |
|---|---|
| [Framework Architecture](docs/ARCHITECTURE.md) | Architecture, components and request execution flow |
| [Test Strategy](docs/TEST_STRATEGY.md) | Scope, approach, execution strategy and risks |
| [Test Cases](docs/TEST_CASES.md) | Detailed test inventory and expected results |
| [Adding New Endpoints](docs/ADDING_NEW_ENDPOINTS.md) | Guide for extending the framework with new API resources |

## Prerequisites

- Python 3.10 or later
- pip
- Git

## Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd reusable-api-test-framework
```

Create and activate a virtual environment.

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables:

```bash
cp .env.example .env
```

Update `.env` with the appropriate configuration.

## Environment Configuration

Example `.env`:

```dotenv
API_ENV=dev
API_BASE_URL=https://jsonplaceholder.typicode.com
API_TOKEN=
API_TIMEOUT=10
API_VERIFY_SSL=true
LOG_LEVEL=INFO
```

Actual `.env` files and secrets are excluded from version control.

## Running Tests

Run the complete test suite:

```bash
pytest -v
```

Run a specific test module:

```bash
pytest -v tests/test_positive.py
```

Run CRUD tests:

```bash
pytest -v tests/test_posts_crud.py
```

Run tests with an HTML report:

```bash
pytest -v --html=reports/api-test-report.html --self-contained-html --css=reporting/report.css
```

Open the generated report:

```bash
open reports/api-test-report.html
```

## Test Coverage

The current suite contains 40 automated test cases across 11 test modules.

| Test Module | Coverage |
|---|---|
| Authentication | Valid and invalid credential response handling |
| Authorization | Authorized, unauthorized and unauthenticated request handling |
| Boundary | First, last and out-of-range resource IDs |
| Fixtures | API client and token manager fixtures |
| Negative | Invalid, negative and nonexistent resource IDs |
| Payload Validation | Empty, invalid and missing-field payloads |
| Positive | Retrieve posts and create a post |
| CRUD | PUT, PATCH and DELETE operations |
| Rate Limit | HTTP 429, Retry-After and retry prevention |
| Schema | Valid and invalid JSON response structures |
| Utilities | Reusable status, field, header and content-type assertions |

## Latest Test Execution

**Execution result: 40 passed, 0 failed**

- Test cases: 40
- Passed: 40
- Failed: 0
- Execution time: 9.28 seconds

HTML report: `reports/api-test-report.html`

## Test Execution Report

The framework generates a detailed, self-contained HTML execution report using `pytest-html`.

### Execution Summary

![API Test Execution Summary](docs/screenshots/api-test-summary.png)

### Individual Test Results

![API Test Results](docs/screenshots/api-test-results.png)

### Report Metadata

![API Test Report Metadata](docs/screenshots/api-test-metadata.png)

## API Under Test

This project uses [JSONPlaceholder](https://jsonplaceholder.typicode.com/) as its sample REST API.

The Posts resource is used to demonstrate API request construction, CRUD operations and response validation.

## Important Testing Limitations

This framework uses **JSONPlaceholder**, a public fake REST API, as its primary API under test. Write operations (POST, PUT, PATCH and DELETE) return simulated responses and do not persist data changes.

The following scenarios use mocked responses to validate framework-level request handling and response processing:

- Authentication and authorization failures.
- Rate-limit responses (HTTP 429) and retry-prevention behavior.
- Invalid, empty and missing request-payload validation errors.

These tests validate the framework's ability to handle expected API responses; they do not verify actual server-side security policies, rate limiting or payload-validation enforcement.

For production-grade integration testing, these scenarios should additionally be executed against a controlled API environment that implements the corresponding server-side capabilities.

## Extending the Framework

The framework is designed to support additional API resources.

To add a new endpoint:

1. Create a dedicated API client under `clients/`.
2. Add reusable test data under `test_data/`.
3. Define response schemas under `schemas/`.
4. Add endpoint-specific tests under `tests/`.
5. Reuse existing fixtures and assertion utilities.

## Project Goals

This project demonstrates practical skills in:

- API test automation architecture.
- Python and Pytest.
- Reusable test framework design.
- Data-driven and parametrized testing.
- API response and schema validation.
- Authentication and authorization test design.
- Defect-oriented negative testing.
- Test reporting and maintainability.

---

**Project:** Reusable API Test Automation Framework
**Language:** Python
**Test Framework:** Pytest
**API Client:** Requests