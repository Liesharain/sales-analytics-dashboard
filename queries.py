"""
SQL query layer.

Reads from `clean_sales_data`, which has these columns:
    Order_ID, customer_name, category, sub_category, city, state,
    region, order_date, sales, discount, profit

Note: there is no `quantity` column in this dataset — "units sold" isn't
available, so KPIs/tables use order COUNT as the volume metric instead.
"""
import pandas as pd
from sqlalchemy import text

from config import TABLE_NAME
from database import engine

TABLE = TABLE_NAME


def _run(query: str, params: dict | None = None) -> pd.DataFrame:
    with engine.connect() as conn:
        return pd.read_sql_query(text(query), conn, params=params or {})


def get_filter_options():
    """Fetch live distinct values from the database to populate dropdowns."""
    regions = _run(f"SELECT DISTINCT region FROM {TABLE} ORDER BY region")["region"].dropna().tolist()
    cities = _run(f"SELECT DISTINCT city FROM {TABLE} ORDER BY city")["city"].dropna().tolist()
    categories = _run(f"SELECT DISTINCT category FROM {TABLE} ORDER BY category")["category"].dropna().tolist()
    return regions, cities, categories


def build_filter_clause(start_date, end_date, regions, categories, cities):
    """Build a parameterized WHERE clause from the active dashboard filters."""
    conditions = []
    params = {}

    if start_date:
        conditions.append("order_date >= :start_date")
        params["start_date"] = start_date
    if end_date:
        conditions.append("order_date <= :end_date")
        params["end_date"] = end_date
    if regions:
        conditions.append("region IN :regions")
        params["regions"] = tuple(regions)
    if categories:
        conditions.append("category IN :categories")
        params["categories"] = tuple(categories)
    if cities:
        conditions.append("city IN :cities")
        params["cities"] = tuple(cities)

    where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    return where_clause, params


def load_summary(start_date, end_date, regions, categories, cities):
    where, params = build_filter_clause(start_date, end_date, regions, categories, cities)
    query = f"""
        SELECT SUM(sales) AS total_sales,
               SUM(profit) AS total_profit,
               AVG(discount) AS avg_discount,
               COUNT(*) AS total_orders
        FROM {TABLE} {where}
    """
    result = _run(query, params)
    if result.empty or result.iloc[0]["total_sales"] is None:
        return {"total_sales": 0, "total_profit": 0, "avg_discount": 0, "total_orders": 0, "profit_margin": 0}

    row = result.iloc[0]
    total_sales = float(row["total_sales"] or 0)
    total_profit = float(row["total_profit"] or 0)
    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "avg_discount": float(row["avg_discount"] or 0),
        "total_orders": int(row["total_orders"] or 0),
        "profit_margin": (total_profit / total_sales) if total_sales else 0,
    }


def load_time_series(start_date, end_date, regions, categories, cities):
    where, params = build_filter_clause(start_date, end_date, regions, categories, cities)
    query = f"""
        SELECT order_date, SUM(sales) AS sales, SUM(profit) AS profit
        FROM {TABLE} {where}
        GROUP BY order_date
        ORDER BY order_date
    """
    return _run(query, params)


def load_breakdowns(start_date, end_date, regions, categories, cities):
    """Returns category, category-share, and top-products (by sub_category) breakdowns."""
    where, params = build_filter_clause(start_date, end_date, regions, categories, cities)

    category_df = _run(
        f"SELECT category, SUM(sales) AS sales FROM {TABLE} {where} GROUP BY category ORDER BY sales DESC", params
    )
    category_share_df = _run(
        f"SELECT category, SUM(sales) AS sales FROM {TABLE} {where} GROUP BY category", params
    )
    top_products_df = _run(
        f"""
        SELECT sub_category, category, SUM(sales) AS sales, COUNT(*) AS orders
        FROM {TABLE} {where}
        GROUP BY sub_category, category
        ORDER BY sales DESC
        LIMIT 10
        """,
        params,
    )
    return category_df, category_share_df, top_products_df
