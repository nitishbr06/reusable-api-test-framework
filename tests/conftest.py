
pytest_plugins = [
    "fixtures.api_fixtures"
]

def pytest_html_report_title(report):
    """Set a custom HTML report title."""
    report.title = "Reusable API Test Framework | Execution Report"


def pytest_metadata(metadata):
    """Add framework information to the HTML report."""
    metadata["Project"] = "Reusable API Test Automation Framework"
    metadata["Framework"] = "Python + Pytest + Requests"
    metadata["API Under Test"] = "JSONPlaceholder"
    metadata["Test Coverage"] = "Functional | Negative | Boundary | CRUD"
    metadata["Schema Validation"] = "JSON Schema"