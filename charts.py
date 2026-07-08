"""
Plotly figure builders. All charts share one visual template (base_layout)
so the dashboard reads as one cohesive product rather than default-themed
Plotly charts bolted together.
"""
from config import CHART_SEQUENCE, COLORS, FONTS


def base_layout(**overrides):
    layout = {
        "paper_bgcolor": COLORS["panel"],
        "plot_bgcolor": COLORS["panel"],
        "font": {"family": FONTS["body"], "color": COLORS["text_muted"], "size": 12},
        "margin": {"t": 20, "r": 20, "l": 50, "b": 40},
        "xaxis": {
            "gridcolor": COLORS["border"],
            "zerolinecolor": COLORS["border"],
            "color": COLORS["text_muted"],
        },
        "yaxis": {
            "gridcolor": COLORS["border"],
            "zerolinecolor": COLORS["border"],
            "color": COLORS["text_muted"],
        },
        "legend": {"orientation": "h", "y": -0.18, "font": {"color": COLORS["text_muted"]}},
        "hoverlabel": {"bgcolor": COLORS["panel_alt"], "font": {"color": COLORS["text"], "family": FONTS["mono"]}},
    }
    layout.update(overrides)
    return layout


def time_series_figure(df):
    return {
        "data": [
            {
                "x": df["order_date"],
                "y": df["sales"],
                "type": "scatter",
                "mode": "lines",
                "name": "Revenue",
                "line": {"color": COLORS["blue"], "width": 2.5, "shape": "spline"},
                "fill": "tozeroy",
                "fillcolor": "rgba(41, 82, 204, 0.08)",
            },
            {
                "x": df["order_date"],
                "y": df["profit"],
                "type": "scatter",
                "mode": "lines",
                "name": "Profit",
                "line": {"color": COLORS["teal"], "width": 2.5, "shape": "spline"},
            },
        ],
        "layout": base_layout(yaxis={"title": "Amount ($)", "gridcolor": COLORS["border"], "color": COLORS["text_muted"]}),
    }


def bar_figure(df, x_col, y_col="sales", color=COLORS["blue"], x_title=""):
    return {
        "data": [
            {
                "x": df[x_col],
                "y": df[y_col],
                "type": "bar",
                "marker": {"color": color, "line": {"width": 0}},
                "marker_line_width": 0,
            }
        ],
        "layout": base_layout(
            xaxis={"title": x_title, "gridcolor": COLORS["border"], "color": COLORS["text_muted"]},
            yaxis={"title": "Sales ($)", "gridcolor": COLORS["border"], "color": COLORS["text_muted"]},
        ),
    }


def category_share_figure(df):
    return {
        "data": [
            {
                "labels": df["category"],
                "values": df["sales"],
                "type": "pie",
                "hole": 0.55,
                "marker": {"colors": CHART_SEQUENCE, "line": {"color": COLORS["panel"], "width": 2}},
                "textfont": {"color": COLORS["text"]},
            }
        ],
        "layout": base_layout(showlegend=True),
    }
