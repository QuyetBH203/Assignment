from app.models.employees import EmployeeStatus
from fastapi import APIRouter, Depends, Request
from typing import Annotated
from app.service.employee_service import get_all_employees_with_filters_service
from core.db import get_db_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.base import PaginatedResponse
from app.schemas.employee_schema import EmployeeSchemaResponse
from app.utils.rate_limiter import employee_rate_limiter


router = APIRouter(prefix="/employees", tags=["employees"])


@router.get("/", response_model=PaginatedResponse[EmployeeSchemaResponse])
async def get_all_employees_with_filters(
    request: Request,
    db: Annotated[AsyncSession, Depends(get_db_session)],
    _: Annotated[None, Depends(employee_rate_limiter)],
    organization_id: int,
    status: EmployeeStatus = EmployeeStatus.ACTIVE,
    location: str | None = None,
    company: str | None = None,
    department: str | None = None,
    position: str | None = None,
    page: int = 1,
    limit: int = 10,
):
    status_str = status.value if status else None
    response = await get_all_employees_with_filters_service(
        db, organization_id, status_str, location, company, department, position, page, limit
    )
    return response
