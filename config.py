"""
Central configuration: environment, constants, and the design token system
(colors / fonts) used across layout.py and charts.py.
"""
import os

# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------
# Set DATABASE_URL to point at your real MySQL instance, e.g.:
#   export DATABASE_URL="mysql+pymysql://user:password@localhost:3306/sales_db"
# If it's not set, the app falls back to a local SQLite demo database that is
# auto-generated with synthetic data so the dashboard is runnable out of the box.
DB_FILENAME = "sales.db"
DB_URL = os.getenv("DATABASE_URL", f"sqlite:///{DB_FILENAME}")
USING_DEMO_DATA = DB_URL.startswith("sqlite:///")

# ---------------------------------------------------------------------------
# Table / view name
# ---------------------------------------------------------------------------
# The table (or view) all queries read from. In MySQL this points at the
# `clean_sales_data` view; in demo mode, database.py seeds a SQLite table
# with the same name and shape.
TABLE_NAME = "clean_sales_data"

# ---------------------------------------------------------------------------
# Design tokens — clean corporate BI theme
# ---------------------------------------------------------------------------
COLORS = {
    "bg": "#F6F7FB",           # page background — soft off-white
    "panel": "#FFFFFF",        # card / panel background
    "panel_alt": "#F0F2F7",    # raised panel (table header, inputs)
    "border": "#E1E4EC",       # hairline borders
    "text": "#1A2233",         # primary text — near-navy ink
    "text_muted": "#667085",   # secondary / label text
    "blue": "#2952CC",         # primary accent — revenue
    "teal": "#12977F",         # secondary accent — profit
    "violet": "#6C5DD3",       # tertiary accent — margin
    "rose": "#D1495B",         # quaternary accent — discount
}

FONTS = {
    "display": "'Manrope', sans-serif",
    "body": "'Inter', sans-serif",
    "mono": "'Inter', sans-serif",  # kept for API compatibility; tabular-nums applied via CSS instead
}

# Consistent categorical color sequence for charts
CHART_SEQUENCE = [COLORS["blue"], COLORS["teal"], COLORS["violet"], COLORS["rose"], "#5B7FDE", "#9AA7BD"]
