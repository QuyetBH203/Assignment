# Test Suite for FastAPI UK eLearning Platform

## Overview

This directory contains unit tests for the FastAPI UK eLearning Platform, focusing on the employee management API.

## Test Structure

```
test/
├── __init__.py
├── conftest.py                    # Shared fixtures and configuration
├── test_employee_controller.py    # Unit tests for employee endpoints
└── README.md                      # This file
```

## Installation

Install the test dependencies:

```bash
uv sync --extra dev
```

### Run with verbose output
```bash
pytest -v
```

### Run specific test file
```bash
pytest test/test_employee_controller.py
```

### Run specific test class
```bash
pytest test/test_employee_controller.py::TestGetAllEmployeesWithFilters
```

### Run specific test case
```bash
pytest test/test_employee_controller.py::TestGetAllEmployeesWithFilters::test_get_employees_success_with_defaults
```

### Run with coverage report
```bash
pytest --cov=app --cov-report=html
```

### Run with coverage report (terminal)
```bash
pytest --cov=app --cov-report=term-missing
```

## Test Cases

### Employee Controller Tests (`test_employee_controller.py`)

The test suite covers the following scenarios for the `GET /employees/` endpoint:

1. **Basic Functionality**
   - ✅ Successful retrieval with default parameters
   - ✅ Retrieval with all filter parameters
   - ✅ Empty results when no matches found
   - ✅ Missing required parameters (validation error)

2. **Status Filtering**
   - ✅ Filter by ACTIVE status
   - ✅ Filter by TERMINATED status
   - ✅ Filter by NOT_STARTED status

3. **Field Filtering**
   - ✅ Filter by location
   - ✅ Filter by company
   - ✅ Filter by department
   - ✅ Filter by position
   - ✅ Multiple filter combinations

4. **Pagination**
   - ✅ Default pagination (page 1, limit 10)
   - ✅ Custom page number
   - ✅ Custom page limit
   - ✅ Pagination metadata validation

5. **Rate Limiting**
   - ✅ Rate limit enforcement (429 error)
   - ✅ Rate limit headers verification

6. **Error Handling**
   - ✅ Service layer exceptions
   - ✅ Database connection errors
   - ✅ Invalid parameters

## Test Fixtures

### `mock_db_session`
Mock database session for testing without actual database connection.

### `mock_rate_limiter`
Mock rate limiter to bypass rate limiting in tests.

### `sample_employees`
Sample employee data for testing various scenarios.

### `sample_paginated_response`
Sample paginated response structure.

## Mocking Strategy

The tests use the following mocking approach:

1. **Database Session**: Mocked using `AsyncMock` to avoid database dependencies
2. **Rate Limiter**: Mocked to test both allowed and rate-limited scenarios
3. **Service Layer**: Mocked to isolate controller logic from business logic

## Writing New Tests

When adding new tests:

1. Follow the naming convention: `test_<functionality>_<scenario>`
2. Use descriptive docstrings
3. Follow the Arrange-Act-Assert pattern
4. Mock external dependencies
5. Add appropriate test markers (`@pytest.mark.unit`, etc.)

Example:
```python
@patch("app.controller.employee_controller.get_db_session")
@patch("app.controller.employee_controller.employee_rate_limiter")
@patch("app.controller.employee_controller.get_all_employees_with_filters_service")
def test_new_functionality(
    self,
    mock_service,
    mock_rate_limiter,
    mock_db_getter
):
    """Test description"""
    # Arrange
    mock_db_getter.return_value = AsyncMock()
    mock_rate_limiter.return_value = None
    mock_service.return_value = expected_response
    
    # Act
    response = client.get("/employees/?organization_id=1")
    
    # Assert
    assert response.status_code == 200
```

## Continuous Integration

These tests are designed to run in CI/CD pipelines. Ensure all tests pass before merging code.

## Coverage Goals

- **Target**: Minimum 80% code coverage
- **Critical paths**: 100% coverage for authentication and authorization
- **Business logic**: 90%+ coverage

## Troubleshooting

### Import Errors
If you encounter import errors, ensure the project root is in your Python path:
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Async Test Issues
Make sure `pytest-asyncio` is installed and configured correctly in `pytest.ini`.

### Mock Issues
Verify that patch paths match the actual import locations in the controller files.

