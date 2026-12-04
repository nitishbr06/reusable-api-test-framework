# API Automation Test Cases

## 1. Overview

This document describes the functional and framework-level test scenarios implemented in the Reusable API Test Automation Framework.

The current suite contains 40 automated tests across 11 test modules.

## 2. Test Case Inventory

| Module | Test Coverage | Test Count |
|---|---|---:|
| test_authentication.py | Authentication response handling | 2 |
| test_authorization.py | Authorized, unauthorized and unauthenticated requests | 3 |
| test_boundary.py | First, last and above-range post IDs | 3 |
| test_fixtures.py | API client, token manager and auth header fixtures | 3 |
| test_negative.py | Nonexistent, invalid and negative post IDs | 3 |
| test_payload_validation.py | Empty, invalid-type and missing-field payloads | 3 |
| test_positive.py | Get all, get single and create post | 3 |
| test_posts_crud.py | PUT, PATCH and DELETE operations | 3 |
| test_rate_limit.py | HTTP 429, Retry-After and no-retry behavior | 6 |
| test_schema.py | Schema validation and actual API response | 5 |
| test_utilities.py | Assertions and validation utilities | 6 |
| **Total** | | **40** |

## 3. Detailed Test Scenarios

### 3.1 Authentication — `test_authentication.py`

| ID | Scenario | Expected Result |
|---|---|---|
| AUTH-001 | Successful authentication response | HTTP 200 and access token response |
| AUTH-002 | Invalid credentials response | HTTP 401 |

These scenarios use mocked responses to validate authentication client behavior.

### 3.2 Authorization — `test_authorization.py`

| ID | Scenario | Expected Result |
|---|---|---|
| AUTHZ-001 | Authorized user accesses a resource | HTTP 200 and bearer token is sent |
| AUTHZ-002 | User with insufficient permission | HTTP 403 |
| AUTHZ-003 | Request without authentication token | HTTP 401 and no Authorization header |

These scenarios validate request construction and mocked response handling.

### 3.3 Boundary Testing — `test_boundary.py`

| ID | Scenario | Expected Result |
|---|---|---|
| BND-001 | Retrieve first post (ID 1) | HTTP 200 |
| BND-002 | Retrieve last known post (ID 100) | HTTP 200 |
| BND-003 | Retrieve post above known range (ID 101) | HTTP 404 |

### 3.4 Fixture Testing — `test_fixtures.py`

| ID | Scenario | Expected Result |
|---|---|---|
| FIX-001 | Initialize posts API client | Client is available |
| FIX-002 | Initialize token manager | Token manager is available |
| FIX-003 | Retrieve authentication headers | Expected headers are returned |

### 3.5 Negative Testing — `test_negative.py`

| ID | Scenario | Expected Result |
|---|---|---|
| NEG-001 | Retrieve nonexistent post | HTTP 404 |
| NEG-002 | Retrieve post using invalid ID | HTTP 404 |
| NEG-003 | Retrieve post using negative ID | HTTP 404 |

### 3.6 Payload Validation — `test_payload_validation.py`

| ID | Scenario | Expected Result |
|---|---|---|
| PAY-001 | Submit empty payload | Simulated HTTP 400 |
| PAY-002 | Submit invalid data types | Simulated HTTP 422 |
| PAY-003 | Submit payload with missing required fields | Simulated HTTP 400 |

All three scenarios use mocked responses because JSONPlaceholder does not enforce these validation rules.

### 3.7 Positive Testing — `test_positive.py`

| ID | Scenario | Expected Result |
|---|---|---|
| POS-001 | Retrieve all posts | HTTP 200 and non-empty list |
| POS-002 | Retrieve a valid post | HTTP 200 and expected post data |
| POS-003 | Create a post | HTTP 201 and expected response fields |

### 3.8 CRUD Testing — `test_posts_crud.py`

| ID | Scenario | Expected Result |
|---|---|---|
| CRUD-001 | Update post using PUT | HTTP 200 and updated fields in response |
| CRUD-002 | Partially update post using PATCH | HTTP 200 and updated title in response |
| CRUD-003 | Delete a post | HTTP 200 |

JSONPlaceholder simulates write operations. These tests do not verify persistent data changes.

### 3.9 Rate-Limit Testing — `test_rate_limit.py`

| ID | Scenario | Expected Result |
|---|---|---|
| RATE-001 | Receive HTTP 429 response | Rate-limit status is handled |
| RATE-002 | Check Retry-After header | Header is available |
| RATE-003 | Validate numeric Retry-After value | Value is interpreted as expected |
| RATE-004 | Validate rate-limit error message | Expected message is returned |
| RATE-005 | Verify no retry behavior | No automatic retry is performed |
| RATE-006 | Verify API client behavior after HTTP 429 | One request is made and HTTP 429 is returned |

Rate-limit scenarios use mocks and do not validate actual server-side rate limiting.

### 3.10 Schema Testing — `test_schema.py`

| ID | Scenario | Expected Result |
|---|---|---|
| SCH-001 | Validate a valid post response | Schema validation passes |
| SCH-002 | Validate missing required field | Schema validation fails |
| SCH-003 | Validate invalid field type | Schema validation fails |
| SCH-004 | Validate invalid response structure | Schema validation fails |
| SCH-005 | Validate actual API response | JSONPlaceholder response matches schema |

### 3.11 Utility Testing — `test_utilities.py`

| ID | Scenario | Expected Result |
|---|---|---|
| UTIL-001 | Validate expected status code | Assertion passes |
| UTIL-002 | Validate JSON field value | Assertion passes |
| UTIL-003 | Validate response header | Assertion passes |
| UTIL-004 | Validate JSON content type | Assertion passes |
| UTIL-005 | Validate incorrect status code | AssertionError is raised |
| UTIL-006 | Validate incorrect JSON field | AssertionError is raised |

## 4. Test Execution

Execute all test cases:

```bash
pytest -v
```

Generate the HTML report:

```bash
pytest -v --html=reports/api-test-report.html --self-contained-html
```

## 5. Execution Results

Latest recorded baseline:

| Metric | Result |
|---|---:|
| Total test cases | 40 |
| Passed | 40 |
| Failed | 0 |
| Test modules | 11 |

## 6. Test Coverage Notes

- Real API behavior is validated for supported JSONPlaceholder endpoints.
- Authentication and authorization responses are mocked.
- Payload-validation errors are mocked.
- Rate-limit responses are mocked.
- CRUD write responses are validated, but persistence is not verified.
- Schema validation includes both local test data and an actual API response.

The test inventory describes implemented automation coverage, not production backend security or performance coverage.