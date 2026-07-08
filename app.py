"""
Sales Analytics Dashboard — entry point.

Run:
    pip install -r requirements.txt
    python app.py

To connect your real MySQL database, create a `.env` file in this folder
(see `.env.example`) instead of setting an environment variable by hand
every time — it's loaded automatically below.
"""
from dotenv import load_dotenv

load_dotenv()  # must run before importing anything that reads DATABASE_URL at import time

from dash import Dash

from callbacks import register_callbacks
from layout import build_layout

app = Dash(__name__, title="Sales Analytics Dashboard")
server = app.server

# Load Google Fonts used by assets/style.css
app.index_string = """
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
"""

app.layout = build_layout()
register_callbacks(app)

if __name__ == "__main__":
    app.run(debug=True)
