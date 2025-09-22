import pandas as pd
import plotly.graph_objects as go

kills = [9, 7, 18, 9, 28, 29, 23, 25]
deaths = [13, 13, 13, 17, 15, 15, 19, 15]



fig = go.Figure()
fig.add_trace(go.Scatter(
    y=kills,

    mode="lines+markers",
    name="kills",
))
fig.add_trace(go.Scatter(
    y=deaths,

    mode="lines+markers",
    name="deaths",
))
fig.update_layout(
    title="Kills vs Deaths per Match",

    legend=dict(x=0, y=1)
)

fig.show()