from app.schemas.base import MetaSchema
from app.utils.rate_limiter import RateLimiter, employee_rate_limiter


def build_meta(result):

    return MetaSchema(
        total_items=result.total,
        total_pages=result.pages,
        current_page=result.page,
        items_per_page=result.size,
    )
