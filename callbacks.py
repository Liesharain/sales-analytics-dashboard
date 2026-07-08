"""Dash callback registration — keeps app.py free of business logic."""
from dash.dependencies import Input, Output

from charts import bar_figure, category_share_figure, time_series_figure
from config import COLORS
from queries import load_breakdowns, load_summary, load_time_series


def register_callbacks(app):
    @app.callback(
        Output("total-sales-value", "children"),
        Output("total-profit-value", "children"),
        Output("profit-margin-value", "children"),
        Output("avg-discount-value", "children"),
        Output("total-orders-value", "children"),
        Output("time-series-chart", "figure"),
        Output("category-chart", "figure"),
        Output("category-share-chart", "figure"),
        Output("top-products-table", "data"),
        Input("date-range", "start_date"),
        Input("date-range", "end_date"),
        Input("region-filter", "value"),
        Input("city-filter", "value"),
        Input("category-filter", "value"),
    )
    def update_dashboard(start_date, end_date, regions, cities, categories):
        summary = load_summary(start_date, end_date, regions, categories, cities)
        series_df = load_time_series(start_date, end_date, regions, categories, cities)
        category_df, share_df, products_df = load_breakdowns(
            start_date, end_date, regions, categories, cities
        )

        return (
            f"${summary['total_sales']:,.0f}",
            f"${summary['total_profit']:,.0f}",
            f"{summary['profit_margin'] * 100:.1f}%",
            f"{summary['avg_discount'] * 100:.1f}%",
            f"{summary['total_orders']:,}",
            time_series_figure(series_df),
            bar_figure(category_df, "category", color=COLORS["teal"], x_title="Category"),
            category_share_figure(share_df),
            products_df.to_dict("records"),
        )
