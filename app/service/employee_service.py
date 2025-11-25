from sqlalchemy.ext.asyncio import AsyncSession
from app.crud.crud_employee import CrudEmployee


async def get_all_employees_with_filters_service(
    db: AsyncSession,
    organization_id: int,
    status: str,
    location: str | None = None,
    company: str | None = None,
    department: str | None = None,
    position: str | None = None,
    page: int = 1,
    limit: int = 10,
):
    crud_employee = CrudEmployee()
    return await crud_employee.get_all_employees_with_filters(
        db, organization_id, status, location, company, department, position, page, limit
    )
