# API Test Automation Strategy

## 1. Objective

Define the approach, scope, execution process and quality criteria for validating REST APIs using the reusable Python API test automation framework.

The strategy focuses on functional correctness, response contract validation, negative scenarios, boundary conditions and reusable automation practices.

## 2. Test Scope

### In Scope

- HTTP methods: GET, POST, PUT, PATCH and DELETE.
- HTTP status code validation.
- Response headers and content type validation.
- JSON response structure and data type validation.
- Positive and negative scenarios.
- Boundary and invalid resource identifiers.
- Request payload validation scenarios.
- Authentication and authorization request handling.
- Rate-limit response handling.
- Reusable API client and fixture validation.
- HTML test reporting.

### Out of Scope

- UI testing.
- Load and stress testing.
- Real production authentication and authorization enforcement.
- Actual server-side rate-limit enforcement.
- Persistent CRUD verification against JSONPlaceholder.
- Performance benchmarking and security penetration testing.

## 3. Test Approach

### 3.1 Positive Testing

Verify that valid requests produce expected responses.

Examples:
- Retrieve all posts.
- Retrieve a valid post by ID.
- Create a post.
- Update a post using PUT.
- Partially update a post using PATCH.
- Delete a post.

### 3.2 Negative Testing

Verify behavior for invalid requests and unexpected inputs.

Examples:
- Retrieve a nonexistent post.
- Use an invalid post ID.
- Use a negative post ID.
- Submit empty or malformed payloads.

Note: JSONPlaceholder does not enforce all server-side validation rules. Payload-validation error responses are therefore simulated using mocks.

### 3.3 Boundary Testing

Validate behavior around known resource boundaries.

Examples:
- First valid post ID.
- Last valid post ID.
- Post ID immediately above the known range.

### 3.4 Contract and Schema Testing

Use JSON Schema to validate:
- Required fields.
- Field data types.
- Response object structure.
- Actual API response compatibility.

### 3.5 Authentication and Authorization Testing

Use mocked responses to validate:
- Authenticated request construction.
- Missing-token request behavior.
- Unauthorized and forbidden response handling.

These tests validate client-side request handling, not actual backend access-control enforcement.

### 3.6 Rate-Limit Testing

Use mocked HTTP 429 responses to validate:
- Rate-limit status handling.
- Retry-After header availability.
- Retry-After value handling.
- No automatic retry behavior in the base client.

Actual server-side rate limiting is not provided by the sample API.

## 4. Test Environment

| Component | Configuration |
|---|---|
| Language | Python |
| Test framework | Pytest |
| HTTP library | Requests |
| Sample API | JSONPlaceholder |
| Schema validation | jsonschema |
| Environment variables | python-dotenv |
| HTML reporting | pytest-html |
| Operating environment | macOS |

Environment configuration is maintained in `.env` and `.env.example`.

Secrets and local environment files must not be committed to source control.

## 5. Test Data Strategy

Test data is maintained separately from test implementation.

Data categories:
- Valid payloads.
- Updated payloads.
- Partial payloads.
- Invalid data types.
- Empty payloads.
- Missing required fields.

Parametrization is used where multiple input variations share the same test logic.

## 6. Execution Strategy

Run the complete suite:

```bash
pytest -v
```

Generate an HTML report:

```bash
pytest -v --html=reports/api-test-report.html --self-contained-html
```

Run an individual module:

```bash
pytest -v tests/test_positive.py
```

Run tests matching a keyword:

```bash
pytest -v -k authentication
```

## 7. Defect and Failure Analysis

When a test fails:

1. Identify the failing test and assertion.
2. Review the HTTP status and response details.
3. Inspect request construction and test data.
4. Check environment configuration.
5. Determine whether the failure is an application issue, framework issue, test-data issue or environment issue.
6. Record reproducible evidence and retest after correction.

Do not automatically retry failed requests in a way that hides genuine defects.

## 8. Entry Criteria

- Python and required dependencies are installed.
- Virtual environment is activated.
- Environment configuration is valid.
- API endpoint is reachable.
- Test data and schemas are available.
- Framework fixtures initialize successfully.

## 9. Exit Criteria

- All planned tests have executed.
- Test failures have been reviewed and classified.
- No unexplained test failures remain for the completed execution.
- HTML execution report is generated.
- Test evidence is available for review.

## 10. Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Public API downtime | Test execution failure | Check service availability and distinguish environment failures |
| Simulated write operations | Cannot verify persistence | Document JSONPlaceholder limitation |
| No real authentication | Security coverage limitation | Use mocks for client-side request handling |
| No real rate limiting | Cannot verify server enforcement | Use mocked 429 responses |
| External test-data changes | Unexpected test failures | Keep assertions focused on stable API contracts |
| Secrets accidentally committed | Security exposure | Use `.gitignore` and environment variables |

## 11. Success Metrics

- Test execution pass/fail results.
- Functional scenario coverage.
- Positive and negative scenario coverage.
- Response schema validation coverage.
- Reusability of API clients and fixtures.
- Availability of execution reports.
- Reproducibility of test results.

## 12. Current Execution Baseline

The current framework baseline contains 40 automated tests across 11 test modules.

Latest recorded execution:
- Total tests: 40
- Passed: 40
- Failed: 0

This baseline reflects the current JSONPlaceholder implementation and mocked scenarios described above. It is not a measure of real backend security or rate-limit coverage.