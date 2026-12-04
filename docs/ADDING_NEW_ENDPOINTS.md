# Adding New API Endpoints

## 1. Purpose

This guide explains how to extend the Reusable API Test Automation Framework by adding new API resources and endpoint operations.

The framework uses reusable base clients, resource-specific API clients, shared fixtures, test data and validation utilities.

## 2. Existing Architecture

New endpoints should follow this structure:

```text
config/
clients/
    base_client.py
    posts_client.py
    new_resource_client.py
fixtures/
test_data/
    posts_data.py
    new_resource_data.py
schemas/
    post_schema.json
    new_resource_schema.json
tests/
    test_new_resource.py
utils/
```

## 3. Step 1 — Create a Resource-Specific API Client

Create a new file inside `clients/`.

Example: `clients/users_client.py`

```python
from clients.base_client import BaseAPIClient


class UsersAPIClient(BaseAPIClient):
    """
    API client for user endpoints.
    """

    ENDPOINT = "/users"

    def get_all_users(self):
        return self.get(self.ENDPOINT)

    def get_user(self, user_id: int):
        return self.get(f"{self.ENDPOINT}/{user_id}")
```

The new client inherits common HTTP functionality from `BaseAPIClient`.

Do not duplicate HTTP session management, timeout handling or common request logic.

## 4. Step 2 — Add Test Data

Create a resource-specific test data file.

Example: `test_data/users_data.py`

```python
VALID_USER_DATA = {
    "name": "Framework Test User",
    "username": "framework_user",
    "email": "framework@example.com"
}
```

Keep request payloads separate from test implementation.

Use synthetic test data and avoid storing real credentials or personal information.

## 5. Step 3 — Add a JSON Schema

Create `schemas/user_schema.json`.

Example:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "User Response Schema",
  "type": "object",
  "required": [
    "id",
    "name",
    "username",
    "email"
  ],
  "properties": {
    "id": {
      "type": "integer"
    },
    "name": {
      "type": "string"
    },
    "username": {
      "type": "string"
    },
    "email": {
      "type": "string"
    }
  },
  "additionalProperties": true
}
```

Adjust required fields and data types according to the actual API contract.

## 6. Step 4 — Create a Fixture

Add a fixture in `fixtures/api_fixtures.py`:

```python
from clients.users_client import UsersAPIClient


@pytest.fixture
def users_client():
    client = UsersAPIClient()
    yield client
    client.close()
```

Ensure `pytest` is imported at the top of the file.

The fixture manages client initialization and teardown.

## 7. Step 5 — Write API Tests

Create `tests/test_users.py`:

```python
from utils.assertions import (
    assert_status_code,
    assert_json_content_type
)
from utils.schema_validator import validate_response


def test_get_all_users(users_client):
    response = users_client.get_all_users()

    assert_status_code(response, 200)
    assert_json_content_type(response)

    users = response.json()
    assert isinstance(users, list)
    assert len(users) > 0


def test_get_single_user(users_client):
    response = users_client.get_user(1)

    assert_status_code(response, 200)
    assert_json_content_type(response)

    validate_response(response.json(), "user_schema.json")
```

Adapt the expected status codes, response fields and schema to the actual endpoint contract.

## 8. Step 6 — Execute the New Tests

Run only the new test module:

```bash
pytest -v tests/test_users.py
```

Run the complete regression suite:

```bash
pytest -v
```

Generate an HTML report:

```bash
pytest -v --html=reports/api-test-report.html --self-contained-html
```

## 9. Step 7 — Review Before Committing

Verify the following:

- Resource-specific client inherits from `BaseAPIClient`.
- Request payloads are maintained separately.
- Response schema reflects the API contract.
- Fixtures close client sessions after execution.
- Positive and negative scenarios are considered.
- Assertions validate status codes and response content.
- Tests do not depend on execution order.
- Secrets are not committed.
- Existing regression tests continue to pass.

Run:

```bash
git diff --check
git status --short
```

## 10. Extension Guidelines

- Reuse existing base client methods wherever possible.
- Avoid duplicating common request logic.
- Keep test data and schemas independent of test code.
- Use parametrization for similar input variations.
- Use mocks only when the actual backend cannot provide the required behavior.
- Clearly document simulated behavior and external API limitations.
- Add new test modules rather than overcrowding existing test files.

## 11. Future Enhancements

Potential extensions include:
- Additional REST resources.
- Authentication token refresh support.
- Environment-specific API endpoints.
- Allure reporting.
- Contract testing.
- CI/CD execution through GitHub Actions.
- Integration with controlled staging environments.