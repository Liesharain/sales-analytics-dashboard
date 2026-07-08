"""
Dash layout definition — clean corporate BI visual system.
Signature element: KPI ticket cards with a colored tab + tabular figures.
"""
from datetime import date

from dash import dash_table, dcc, html

from config import USING_DEMO_DATA
from queries import get_filter_options

# Fetched once at startup. Fine for this app's scale (single dashboard instance,
# filter values don't change at runtime); re-run the app if the underlying data changes.
REGIONS, CITIES, CATEGORIES = get_filter_options()

DATA_START = date(2015, 1, 1)
DATA_END = date(2018, 12, 31)


def kpi_ticket(ticket_id: str, label: str, accent: str):
    """One KPI 'ticket stub' card. Value is filled in by the callback."""
    return html.Div(
        className="kpi-ticket",
        style={"borderLeftColor": accent},
        children=[
            html.Span(label, className="kpi-label"),
            html.Span(id=f"{ticket_id}-value", className="kpi-value"),
            html.Span(id=f"{ticket_id}-sub", className="kpi-sub"),
        ],
    )


def build_layout():
    data_source_note = (
        "Demo mode — running on synthetic data (SQLite). Set DATABASE_URL to connect your MySQL database."
        if USING_DEMO_DATA
        else "Connected to MySQL"
    )

    return html.Div(
        className="app-shell",
        children=[
            # Header
            html.Div(
                className="header-bar",
                children=[
                    html.Div(
                        children=[
                            html.Span("SALES ANALYTICS", className="eyebrow"),
                            html.H1("Tamil Nadu Sales Performance"),
                        ]
                    ),
                    html.Div(data_source_note, id="data-source-note", className="source-note"),
                ],
            ),
            # Filter strip
            html.Div(
                className="filter-strip",
                children=[
                    html.Div(
                        className="filter-field",
                        children=[
                            html.Label("Date range"),
                            dcc.DatePickerRange(
                                id="date-range",
                                start_date=DATA_START,
                                end_date=DATA_END,
                                min_date_allowed=DATA_START,
                                max_date_allowed=DATA_END,
                                display_format="MMM D, YYYY",
                            ),
                        ],
                    ),
                    html.Div(
                        className="filter-field",
                        children=[
                            html.Label("Region"),
                            dcc.Dropdown(
                                id="region-filter",
                                options=[{"label": r, "value": r} for r in REGIONS],
                                multi=True,
                                placeholder="All regions",
                            ),
                        ],
                    ),
                    html.Div(
                        className="filter-field",
                        children=[
                            html.Label("City"),
                            dcc.Dropdown(
                                id="city-filter",
                                options=[{"label": c, "value": c} for c in CITIES],
                                multi=True,
                                placeholder="All cities",
                            ),
                        ],
                    ),
                    html.Div(
                        className="filter-field",
                        children=[
                            html.Label("Category"),
                            dcc.Dropdown(
                                id="category-filter",
                                options=[{"label": c, "value": c} for c in CATEGORIES],
                                multi=True,
                                placeholder="All categories",
                            ),
                        ],
                    ),
                ],
            ),
            # KPI row
            html.Div(
                className="kpi-row",
                children=[
                    kpi_ticket("total-sales", "Total Revenue", "var(--blue)"),
                    kpi_ticket("total-profit", "Total Profit", "var(--teal)"),
                    kpi_ticket("profit-margin", "Profit Margin", "var(--violet)"),
                    kpi_ticket("avg-discount", "Avg. Discount", "var(--rose)"),
                    kpi_ticket("total-orders", "Total Orders", "var(--blue)"),
                ],
            ),
            # Row 1: revenue trend, category breakdown, category share — side by side
            html.Div(
                className="chart-grid",
                children=[
                    html.Div(
                        className="panel",
                        children=[
                            html.H2("Revenue & Profit Over Time"),
                            dcc.Graph(id="time-series-chart", config={"displayModeBar": False}),
                        ],
                    ),
                    html.Div(
                        className="panel",
                        children=[
                            html.H2("Sales by Category"),
                            dcc.Graph(id="category-chart", config={"displayModeBar": False}),
                        ],
                    ),
                    html.Div(
                        className="panel",
                        children=[
                            html.H2("Category Share"),
                            dcc.Graph(id="category-share-chart", config={"displayModeBar": False}),
                        ],
                    ),
                ],
            ),
            # Top products table
            html.Div(
                className="panel",
                children=[
                    html.H2("Top 10 Products"),
                    dash_table.DataTable(
                        id="top-products-table",
                        columns=[
                            {"name": "Sub Category", "id": "sub_category"},
                            {"name": "Category", "id": "category"},
                            {"name": "Sales", "id": "sales", "type": "numeric", "format": {"specifier": "$,.2f"}},
                            {"name": "Orders", "id": "orders", "type": "numeric"},
                        ],
                        style_as_list_view=True,
                        style_cell={
                            "backgroundColor": "var(--panel)",
                            "color": "var(--text)",
                            "border": "none",
                            "borderBottom": "1px solid var(--border)",
                            "padding": "12px 16px",
                            "fontFamily": "var(--font-body)",
                            "textAlign": "left",
                        },
                        style_header={
                            "backgroundColor": "var(--panel-alt)",
                            "color": "var(--text-muted)",
                            "fontFamily": "var(--font-body)",
                            "fontWeight": "600",
                            "textTransform": "uppercase",
                            "fontSize": "11px",
                            "letterSpacing": "0.05em",
                            "border": "none",
                        },
                        style_data_conditional=[
                            {
                                "if": {"column_id": ["sales", "orders"]},
                                "fontVariantNumeric": "tabular-nums",
                                "fontWeight": "500",
                            }
                        ],
                        page_size=10,
                    ),
                ],
            ),
            html.Div(className="footer-note", children="Built with Dash + SQLAlchemy · Portfolio project"),
        ],
    )
