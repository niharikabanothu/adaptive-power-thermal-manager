"""
app.py
Dashboard visualizing power/performance/thermal trends and throttling
events across collected datasets.

Usage:
    python app.py
    Then open http://127.0.0.1:8050 in a browser.
"""

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

DATA_PATH = "../data/sample_readings.csv"

app = Dash(__name__)

df = pd.read_csv(DATA_PATH, parse_dates=["timestamp"])

power_fig = px.line(
    df,
    x="timestamp",
    y=["cpu_power_w", "gpu_power_w", "display_power_w"],
    title="Power Draw by Subsystem",
)

thermal_fig = px.line(
    df,
    x="timestamp",
    y="temperature_c",
    title="Temperature Over Time",
)

app.layout = html.Div(
    [
        html.H1("Adaptive Power-Thermal Management Dashboard"),
        dcc.Graph(figure=power_fig),
        dcc.Graph(figure=thermal_fig),
    ]
)

if __name__ == "__main__":
    app.run_server(debug=True)
