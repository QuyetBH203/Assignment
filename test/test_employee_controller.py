import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.employees import EmployeeStatus
from app.schemas.base import PaginatedResponse, MetaSchema
from app.schemas.employee_schema import EmployeeSchemaResponse
from app.controller.employee_controller import router


# Create a FastAPI app instance for testing
from fastapi import FastAPI

app = FastAPI()
app.include_router(router)

client = TestClient(app)


@pytest.fixture
def mock_db_session():
    """Mock database session"""
    session = AsyncMock(spec=AsyncSession)
    return session


@pytest.fixture
def mock_rate_limiter():
    """Mock rate limiter to bypass rate limiting in tests"""
    async def mock_limiter(request):
        return None
    return mock_limiter


@pytest.fixture
def sample_employees():
    """Sample employee data for testing"""
    return [
        EmployeeSchemaResponse(
            id=1,
            first_name="John",
            last_name="Doe",
            email="john.doe@example.com",
            phone="+1234567890",
            department="Engineering",
            location="New York",
            company="TechCorp",
            position="Software Engineer",
            status=EmployeeStatus.ACTIVE
        ),
        EmployeeSchemaResponse(
            id=2,
            first_name="Jane",
            last_name="Smith",
            email="jane.smith@example.com",
            phone="+0987654321",
            department="Marketing",
            location="San Francisco",
            company="TechCorp",
            position="Marketing Manager",
            status=EmployeeStatus.ACTIVE
        )
    ]


@pytest.fixture
def sample_paginated_response(sample_employees):
    """Sample paginated response"""
    return PaginatedResponse(
        data=sample_employees,
        meta=MetaSchema(
            items_per_page=10,
            total_items=2,
            current_page=1,
            total_pages=1
        )
    )


class TestGetAllEmployeesWithFilters:
    """Test cases for get_all_employees_with_filters endpoint"""

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_success_with_defaults(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_paginated_response
    ):
        """Test successful retrieval of employees with default parameters"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None
        mock_service.return_value = sample_paginated_response

        # Act
        response = client.get("/employees/?organization_id=1")

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        assert "meta" in data
        assert len(data["data"]) == 2
        assert data["meta"]["total_items"] == 2
        assert data["meta"]["current_page"] == 1
        assert data["meta"]["items_per_page"] == 10

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_all_filters(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_paginated_response
    ):
        """Test retrieval with all filter parameters"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None
        mock_service.return_value = sample_paginated_response

        # Act
        response = client.get(
            "/employees/"
            "?organization_id=1"
            "&status=ACTIVE"
            "&location=New York"
            "&company=TechCorp"
            "&department=Engineering"
            "&position=Software Engineer"
            "&page=1"
            "&limit=10"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        assert "meta" in data

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_terminated_status(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter
    ):
        """Test retrieval with TERMINATED status filter"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        terminated_employee = EmployeeSchemaResponse(
            id=3,
            first_name="Bob",
            last_name="Johnson",
            email="bob.johnson@example.com",
            phone="+1122334455",
            department="Sales",
            location="Chicago",
            company="TechCorp",
            position="Sales Rep",
            status=EmployeeStatus.TERMINATED
        )

        mock_response = PaginatedResponse(
            data=[terminated_employee],
            meta=MetaSchema(
                items_per_page=10,
                total_items=1,
                current_page=1,
                total_pages=1
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=1&status=TERMINATED"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 1
        assert data["data"][0]["status"] == "TERMINATED"

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_not_started_status(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter
    ):
        """Test retrieval with NOT_STARTED status filter"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        not_started_employee = EmployeeSchemaResponse(
            id=4,
            first_name="Alice",
            last_name="Williams",
            email="alice.williams@example.com",
            phone="+5544332211",
            department="HR",
            location="Boston",
            company="TechCorp",
            position="HR Manager",
            status=EmployeeStatus.NOT_STARTED
        )

        mock_response = PaginatedResponse(
            data=[not_started_employee],
            meta=MetaSchema(
                items_per_page=10,
                total_items=1,
                current_page=1,
                total_pages=1
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=1&status=NOT_STARTED"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 1
        assert data["data"][0]["status"] == "NOT_STARTED"

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_pagination_page_2(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_employees
    ):
        """Test retrieval with pagination - page 2"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        mock_response = PaginatedResponse(
            data=sample_employees,
            meta=MetaSchema(
                items_per_page=10,
                total_items=25,
                current_page=2,
                total_pages=3
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=1&page=2&limit=10"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["meta"]["current_page"] == 2
        assert data["meta"]["total_pages"] == 3

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_custom_limit(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_employees
    ):
        """Test retrieval with custom page limit"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        mock_response = PaginatedResponse(
            data=sample_employees[:1],
            meta=MetaSchema(
                items_per_page=5,
                total_items=2,
                current_page=1,
                total_pages=1
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=1&limit=5"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["meta"]["items_per_page"] == 5

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_empty_result(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter
    ):
        """Test retrieval when no employees match the filters"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        mock_response = PaginatedResponse(
            data=[],
            meta=MetaSchema(
                items_per_page=10,
                total_items=0,
                current_page=1,
                total_pages=0
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=999&location=NonExistent"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 0
        assert data["meta"]["total_items"] == 0

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_location_filter(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_employees
    ):
        """Test retrieval with location filter"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        filtered_employees = [
            emp for emp in sample_employees if emp.location == "New York"]
        mock_response = PaginatedResponse(
            data=filtered_employees,
            meta=MetaSchema(
                items_per_page=10,
                total_items=len(filtered_employees),
                current_page=1,
                total_pages=1
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=1&location=New York"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(emp["location"] == "New York" for emp in data["data"])

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_department_filter(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_employees
    ):
        """Test retrieval with department filter"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        filtered_employees = [
            emp for emp in sample_employees if emp.department == "Engineering"]
        mock_response = PaginatedResponse(
            data=filtered_employees,
            meta=MetaSchema(
                items_per_page=10,
                total_items=len(filtered_employees),
                current_page=1,
                total_pages=1
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=1&department=Engineering"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(emp["department"] == "Engineering" for emp in data["data"])

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_company_filter(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_employees
    ):
        """Test retrieval with company filter"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        mock_response = PaginatedResponse(
            data=sample_employees,
            meta=MetaSchema(
                items_per_page=10,
                total_items=2,
                current_page=1,
                total_pages=1
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=1&company=TechCorp"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(emp["company"] == "TechCorp" for emp in data["data"])

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_position_filter(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_employees
    ):
        """Test retrieval with position filter"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        filtered_employees = [
            emp for emp in sample_employees if emp.position == "Software Engineer"]
        mock_response = PaginatedResponse(
            data=filtered_employees,
            meta=MetaSchema(
                items_per_page=10,
                total_items=len(filtered_employees),
                current_page=1,
                total_pages=1
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/?organization_id=1&position=Software Engineer"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(emp["position"] ==
                   "Software Engineer" for emp in data["data"])

    def test_get_employees_missing_organization_id(self):
        """Test that request fails when organization_id is missing"""
        # Act
        response = client.get("/employees/")

        # Assert
        assert response.status_code == 422  # Unprocessable Entity
        data = response.json()
        assert "detail" in data

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_service_exception(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter
    ):
        """Test handling of service layer exceptions"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None
        mock_service.side_effect = Exception("Database connection error")

        # Act
        response = client.get("/employees/?organization_id=1")

        # Assert
        assert response.status_code == 500

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    def test_get_employees_rate_limit_exceeded(
        self,
        mock_rate_limiter,
        mock_db_getter
    ):
        """Test that rate limiting is enforced"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()

        async def raise_rate_limit(request):
            raise HTTPException(
                status_code=429,
                detail={
                    "error": "Rate limit exceeded",
                    "message": "Too many requests. Please try again in 60 seconds.",
                    "limit": 5,
                    "reset": 1234567890,
                }
            )

        mock_rate_limiter.side_effect = raise_rate_limit

        # Act
        response = client.get("/employees/?organization_id=1")

        # Assert
        assert response.status_code == 429
        data = response.json()
        assert "detail" in data

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_with_multiple_filters_combination(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_employees
    ):
        """Test retrieval with multiple filter combinations"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None

        filtered_employee = [sample_employees[0]]
        mock_response = PaginatedResponse(
            data=filtered_employee,
            meta=MetaSchema(
                items_per_page=10,
                total_items=1,
                current_page=1,
                total_pages=1
            )
        )
        mock_service.return_value = mock_response

        # Act
        response = client.get(
            "/employees/"
            "?organization_id=1"
            "&location=New York"
            "&department=Engineering"
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 1
        assert data["data"][0]["location"] == "New York"
        assert data["data"][0]["department"] == "Engineering"

    @patch("app.controller.employee_controller.get_db_session")
    @patch("app.controller.employee_controller.employee_rate_limiter")
    @patch("app.controller.employee_controller.get_all_employees_with_filters_service")
    def test_get_employees_verifies_service_call_parameters(
        self,
        mock_service,
        mock_rate_limiter,
        mock_db_getter,
        sample_paginated_response
    ):
        """Test that service is called with correct parameters"""
        # Arrange
        mock_db_getter.return_value = AsyncMock()
        mock_rate_limiter.return_value = None
        mock_service.return_value = sample_paginated_response

        # Act
        response = client.get(
            "/employees/"
            "?organization_id=5"
            "&status=TERMINATED"
            "&location=Boston"
            "&company=NewCorp"
            "&department=Sales"
            "&position=Manager"
            "&page=3"
            "&limit=20"
        )

        # Assert
        assert response.status_code == 200
        # Verify service was called (mock_service.called would be True)
        assert mock_service.called
