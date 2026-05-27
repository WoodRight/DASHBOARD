from typing import Any
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

METRIC_SQL: dict[str, tuple[str, str]] = {
    "revenue":      ("analytics.fact_sales", "COALESCE(SUM(amount),0)"),
    "gross_profit": ("analytics.fact_sales", "COALESCE(SUM(amount - cost),0)"),
    "margin_pct":   ("analytics.fact_sales",
                     "CASE WHEN SUM(amount)=0 THEN 0 ELSE SUM(amount-cost)/NULLIF(SUM(amount),0)*100 END"),
    "deals_count":  ("analytics.fact_sales", "COUNT(*)"),
    "aov":          ("analytics.fact_sales",
                     "CASE WHEN COUNT(*)=0 THEN 0 ELSE SUM(amount)/COUNT(*) END"),
}

DIMENSION_SQL: dict[str, str] = {
    "branch": "branch_id",
    "manager": "manager_id",
    "product": "product_id",
    "channel": "channel_id",
    "date": "date",
    "stage": "stage",
}


async def run_widget_query(
    db: AsyncSession,
    org_id: str,
    widget_config: dict[str, Any],
    runtime_filters: dict[str, Any],
) -> dict[str, Any]:
    metric_key = widget_config.get("metric")
    dimension = widget_config.get("dimension")
    limit = int(widget_config.get("limit", 100))

    if metric_key not in METRIC_SQL:
        return {"metric": metric_key, "rows": [], "error": "unknown_metric"}

    table, expr = METRIC_SQL[metric_key]
    dim_col = DIMENSION_SQL.get(dimension) if dimension else None

    where = ["tenant_id = :tenant_id"]
    params: dict[str, Any] = {"tenant_id": org_id}

    if dim_col:
        sql = f"""
            SELECT {dim_col}::text AS dim, {expr} AS value
            FROM {table}
            WHERE {' AND '.join(where)}
            GROUP BY {dim_col}
            ORDER BY value DESC
            LIMIT :limit
        """
        params["limit"] = limit
        rows = (await db.execute(text(sql), params)).all()
        return {
            "metric": metric_key,
            "dimension": dimension,
            "rows": [{"dim": r.dim, "value": float(r.value or 0)} for r in rows],
        }
    else:
        sql = f"SELECT {expr} AS value FROM {table} WHERE {' AND '.join(where)}"
        row = (await db.execute(text(sql), params)).first()
        return {
            "metric": metric_key,
            "value": float((row.value if row else 0) or 0),
        } 
