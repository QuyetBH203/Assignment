from sqlalchemy.ext.asyncio import AsyncSession
from fastapi_pagination.ext.sqlalchemy import paginate
from fastapi_pagination.default import Params
from app.models.employees import Employees, EmployeeStatus
from app.models.organizations import Organization
from sqlalchemy import select
from typing import Any
from app.schemas.base import PaginatedResponse
from app.utils import build_meta


class CrudEmployee:

    DEFAULT_COLUMNS = ["id", "first_name", "last_name", "email", "status"]
    REQUIRED_COLUMNS = ["id", "status"]

    async def _get_organization_column_config(
        self, db: AsyncSession, organization_id: int
    ) -> dict | None:
        org_query = select(Organization.column_config).where(
            Organization.id == organization_id
        )
        org_result = await db.execute(org_query)
        return org_result.scalar_one_or_none()

    def _extract_configured_columns(self, column_config: dict | None) -> list[str]:
        if column_config and isinstance(column_config, dict):
            configured_columns = column_config.get(
                "columns", self.DEFAULT_COLUMNS)
        else:
            configured_columns = self.DEFAULT_COLUMNS.copy()

        if not isinstance(configured_columns, list):
            configured_columns = self.DEFAULT_COLUMNS.copy()
        else:
            configured_columns = configured_columns.copy()

        for required_col in self.REQUIRED_COLUMNS:
            if required_col not in configured_columns:
                if required_col == "id":
                    configured_columns.insert(0, required_col)
                else:
                    configured_columns.append(required_col)

        return configured_columns

    def _build_select_fields(
        self, configured_columns: list[str], use_labels: bool = False
    ) -> list:
        select_fields = []
        for col_name in configured_columns:
            if hasattr(Employees, col_name):
                column = getattr(Employees, col_name)
                if use_labels:
                    column = column.label(col_name)
                select_fields.append(column)
        return select_fields

    def _build_base_query(self, select_fields: list, organization_id: int):
        query = select(*select_fields).where(
            Employees.organization_id == organization_id
        )
        return query

    def _apply_filters(
        self,
        query,
        status: str | None = None,
        location: str | None = None,
        company: str | None = None,
        department: str | None = None,
        position: str | None = None,
    ):
        if status:
            try:
                status_enum = EmployeeStatus(status)
                query = query.where(Employees.status == status_enum)
            except ValueError:
                pass

        if location:
            query = query.where(Employees.location == location)

        if company:
            query = query.where(Employees.company == company)

        if department:
            query = query.where(Employees.department == department)

        if position:
            query = query.where(Employees.position == position)

        return query

    async def get_all_employees_with_filters(
        self,
        db: AsyncSession,
        organization_id: int,
        status: str | None = None,
        location: str | None = None,
        company: str | None = None,
        department: str | None = None,
        position: str | None = None,
        page: int = 1,
        limit: int = 10,
    ):
        column_config = await self._get_organization_column_config(db, organization_id)
        configured_columns = self._extract_configured_columns(column_config)

        select_fields = self._build_select_fields(
            configured_columns, use_labels=False)

        query = self._build_base_query(select_fields, organization_id)
        query = self._apply_filters(
            query, status, location, company, department, position)

        params = Params(page=page, size=limit)
        result = await paginate(db, query, params)

        return PaginatedResponse(
            data=result.items,
            meta=build_meta(result),
        )
