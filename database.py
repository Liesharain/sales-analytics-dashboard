"""
Database connection handling.

- If DATABASE_URL is set (e.g. to your MySQL connection string), we connect to it
  directly and read from the `clean_sales_data` view.
- Otherwise, we spin up a local SQLite file seeded with synthetic data that mirrors
  the SAME schema as the real MySQL view (Tamil Nadu grocery sales), so the app
  behaves identically in demo mode and in production.
"""
import random
from datetime import date, timedelta

import pandas as pd
from sqlalchemy import create_engine

from config import DB_FILENAME, DB_URL, TABLE_NAME, USING_DEMO_DATA

REGIONS = ["North", "South", "East", "West", "Central"]

CITIES = [
    "Chennai", "Coimbatore", "Madurai", "Tiruchirappalli", "Salem",
    "Vellore", "Karur", "Viluppuram", "Pudukottai", "Perambalur", "Krishnagiri",
]

CATEGORY_SUBCATEGORIES = {
    "Oil & Masala": ["Masalas", "Spices", "Cooking Oil"],
    "Bakery": ["Cakes", "Breads & Buns", "Cookies"],
    "Fruits & Veggies": ["Organic Vegetables", "Fresh Vegetables", "Organic Fruits"],
    "Snacks": ["Cookies", "Chips", "Namkeen"],
    "Beverages": ["Juices", "Soft Drinks", "Tea & Coffee"],
    "Eggs, Meat & Fish": ["Poultry", "Seafood", "Mutton"],
}

FIRST_NAMES = [
    "Harish", "Krithika", "Rumaiza", "Sudeep", "Alan", "Aditi", "Shah",
    "Divya", "Karthik", "Meena", "Suresh", "Priya", "Arun", "Lakshmi",
]


def _generate_demo_dataframe(n_orders: int = 3000) -> pd.DataFrame:
    """Create a synthetic dataset shaped exactly like the real `clean_sales_data` view."""
    start_date = date(2015, 1, 1)
    end_date = date(2018, 12, 31)
    total_days = (end_date - start_date).days + 1

    rows = []
    for i in range(1, n_orders + 1):
        order_date = start_date + timedelta(days=random.randrange(total_days))
        category = random.choice(list(CATEGORY_SUBCATEGORIES.keys()))
        sub_category = random.choice(CATEGORY_SUBCATEGORIES[category])
        sales = random.randint(500, 3500)
        discount = round(random.uniform(0.05, 0.35), 2)
        profit = round(sales * random.uniform(0.05, 0.35), 2)

        rows.append(
            {
                "Order_ID": f"OD{i}",
                "customer_name": random.choice(FIRST_NAMES),
                "category": category,
                "sub_category": sub_category,
                "city": random.choice(CITIES),
                "state": "Tamil Nadu",
                "region": random.choice(REGIONS),
                "order_date": order_date.isoformat(),
                "sales": sales,
                "discount": discount,
                "profit": profit,
            }
        )
    return pd.DataFrame(rows)


def get_engine():
    """
    Return a SQLAlchemy engine.

    In demo mode, also seeds the SQLite file with synthetic data (matching the real
    MySQL schema) the first time it's created. In production (MySQL) mode, this
    simply connects — it assumes `clean_sales_data` already exists in your database.
    """
    engine = create_engine(DB_URL, echo=False, pool_pre_ping=True, pool_recycle=3600)

    if USING_DEMO_DATA:
        import os

        if not os.path.exists(DB_FILENAME):
            df = _generate_demo_dataframe()
            df.to_sql(TABLE_NAME, engine, if_exists="replace", index=False)

    return engine


engine = get_engine()
