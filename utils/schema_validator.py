
import json
from pathlib import Path

from jsonschema import validate
from jsonschema.exceptions import ValidationError


SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schemas"


def load_schema(schema_name: str) -> dict:
    """Load a JSON schema from the schemas directory."""
    schema_path = SCHEMA_DIR / schema_name

    with schema_path.open("r", encoding="utf-8") as schema_file:
        return json.load(schema_file)


def validate_response(response_data: dict, schema_name: str) -> None:
    """Validate response JSON against a named JSON schema."""
    schema = load_schema(schema_name)
    validate(instance=response_data, schema=schema)
