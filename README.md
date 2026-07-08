# Sales Analytics Dashboard

An interactive sales analytics dashboard built with **Dash**, **Plotly**, **SQLAlchemy**,
and **MySQL**. Ships with a synthetic "demo mode" so it runs immediately with zero setup,
and switches to your real MySQL database as soon as you set one environment variable.

## Project structure

```
sales_dashboard/
├── app.py            # Entry point: creates the Dash app and runs the server
├── config.py          # Design tokens (colors/fonts) + domain constants
├── database.py         # DB engine + synthetic demo-data generator
├── queries.py          # All SQL query functions (parameterized, injection-safe)
├── charts.py          # Themed Plotly figure builders
├── layout.py          # Dash layout (header, filters, KPI cards, chart grid)
├── callbacks.py        # Wires filters -> queries -> charts
├── assets/style.css   # Custom CSS theme (auto-loaded by Dash)
└── requirements.txt
```

## Running locally

```bash
pip install -r requirements.txt
python app.py
```

By default this runs in **demo mode**: a local SQLite file (`sales.db`) is created and
seeded with 800 rows of synthetic orders, so you can see the dashboard working immediately.

## Connecting your MySQL database

1. Make sure you have a table shaped like this (or a view that produces this shape):

   ```sql
   CREATE TABLE sales (
       order_id         INT PRIMARY KEY,
       order_date       DATE,
       region           VARCHAR(50),
       country          VARCHAR(50),
       product_category VARCHAR(50),
       product_name     VARCHAR(100),
       quantity         INT,
       sales            DECIMAL(10,2),
       profit           DECIMAL(10,2),
       discount         DECIMAL(4,2)
   );
   ```

   If your real schema is normalized (separate `orders`, `products`, `customers` tables),
   create a `VIEW` that joins them into this shape — that way `queries.py` doesn't change at all.

2. Set the connection string and run:

   ```bash
   export DATABASE_URL="mysql+pymysql://<user>:<password>@<host>:3306/<database>"
   python app.py
   ```

   The header will switch from "Demo mode" to "Connected to MySQL" automatically.

## Design notes

The visual theme ("trading ledger"): deep ink-navy background, gold accent for revenue,
teal for profit, monospace tabular figures on KPI cards and tables for a terminal/ledger feel.
Palette and fonts are centralized in `config.py` / `assets/style.css` so the whole look can be
re-themed from one place.
