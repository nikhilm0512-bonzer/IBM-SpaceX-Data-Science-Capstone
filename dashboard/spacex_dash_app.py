"""IBM SpaceX Falcon 9 capstone dashboard.
Install dependencies: python -m pip install -r requirements.txt
Run: python dashboard/spacex_dash_app.py
Open http://127.0.0.1:8050
"""
from pathlib import Path
import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

DATA_URL = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
LOCAL_CSV = Path(__file__).with_name("spacex_launch_dash.csv")

def load_data():
    frame = pd.read_csv(LOCAL_CSV if LOCAL_CSV.exists() else DATA_URL)
    required = {"Launch Site", "Payload Mass (kg)", "class", "Booster Version Category"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Dataset missing required columns: {sorted(missing)}")
    frame["Payload Mass (kg)"] = pd.to_numeric(frame["Payload Mass (kg)"], errors="coerce")
    frame["class"] = pd.to_numeric(frame["class"], errors="coerce")
    return frame.dropna(subset=["Launch Site", "class"])

spacex_df = load_data()
sites = sorted(spacex_df["Launch Site"].dropna().unique())
payload_min = max(0, int(spacex_df["Payload Mass (kg)"].min() // 1000 * 1000))
payload_max = int(((spacex_df["Payload Mass (kg)"].max() + 999) // 1000) * 1000)
app = Dash(__name__)
app.title = "SpaceX Falcon 9 Launch Dashboard"
app.layout = html.Div([
    html.H1("SpaceX Falcon 9 Launch Records Dashboard", style={"textAlign": "center"}),
    html.Label("Select a Launch Site:"),
    dcc.Dropdown(
        id="site-dropdown",
        options=[{"label": "All Sites", "value": "ALL"}] + [{"label": s, "value": s} for s in sites],
        value="ALL", placeholder="Select a Launch Site here", searchable=True,
    ),
    html.Br(),
    html.Label("Payload Mass Range (kg):"),
    dcc.RangeSlider(
        id="payload-slider", min=payload_min, max=payload_max, step=1000,
        marks={i: str(i) for i in range(payload_min, payload_max + 1, 1000)},
        value=[payload_min, payload_max], allowCross=False,
    ),
    html.Div([
        dcc.Graph(id="success-pie-chart"),
        dcc.Graph(id="success-payload-scatter-chart"),
    ], style={"display": "grid", "gridTemplateColumns": "repeat(auto-fit,minmax(360px,1fr))", "gap": "16px"}),
    html.P("Source: IBM Skills Network SpaceX capstone dataset", style={"textAlign": "center"}),
], style={"maxWidth": "1200px", "margin": "auto", "padding": "24px"})

@app.callback(Output("success-pie-chart", "figure"), Input("site-dropdown", "value"))
def update_pie(selected_site):
    data = spacex_df if selected_site == "ALL" else spacex_df[spacex_df["Launch Site"] == selected_site]
    counts = data["class"].value_counts().reindex([0, 1], fill_value=0)
    names = ["Unsuccessful", "Successful"]
    return px.pie(values=counts.values, names=names, title="Launch Outcomes", hole=0.35)

@app.callback(
    Output("success-payload-scatter-chart", "figure"),
    Input("site-dropdown", "value"), Input("payload-slider", "value"),
)
def update_scatter(selected_site, payload_range):
    low, high = payload_range
    data = spacex_df[spacex_df["Payload Mass (kg)"].between(low, high, inclusive="both")]
    if selected_site != "ALL":
        data = data[data["Launch Site"] == selected_site]
    fig = px.scatter(
        data, x="Payload Mass (kg)", y="class", color="Booster Version Category",
        hover_data=["Launch Site"], title="Payload Mass vs Landing Outcome",
        labels={"class": "Landing Outcome (0 = unsuccessful, 1 = successful)"},
    )
    fig.update_yaxes(tickmode="array", tickvals=[0, 1], ticktext=["Unsuccessful", "Successful"])
    return fig

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=8050)
