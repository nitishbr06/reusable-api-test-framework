
VALID_POST_PAYLOAD = {
    "title": "API Framework Test",
    "body": "Testing reusable API automation framework",
    "userId": 1
}

UPDATED_POST_PAYLOAD = {
    "title": "Updated API Framework Test",
    "body": "Testing PUT request",
    "userId": 1
}

PARTIAL_POST_PAYLOAD = {
    "title": "Partially Updated Post"
}

INVALID_POST_PAYLOAD = {
    "title": 123,
    "body": None,
    "userId": "invalid"
}

EMPTY_POST_PAYLOAD = {}
