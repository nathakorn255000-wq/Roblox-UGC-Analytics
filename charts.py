"""Plotly figures used by the interactive dashboard."""
import plotly.express as px
import plotly.graph_objects as go
from analysis import distribution

BG = "#0B1020"
PANEL = "#151D32"
TEXT = "#EDF2FF"
BLUE = "#49A9FF"
PURPLE = "#8972FF"
GREEN = "#43D9B0"
RED = "#FF788E"
COLORS = ["#8972FF","#49A9FF","#43D9B0","#E8B95C","#AEB7FF","#F58CC9","#20B6C8","#B485EE","#6A81BD","#F99C72","#475675"]

def style(fig):
    fig.update_layout(template="plotly_dark", paper_bgcolor=BG, plot_bgcolor=BG,
        font=dict(color=TEXT, family="Arial"), margin=dict(l=18,r=32,t=52,b=36),
        hoverlabel=dict(bgcolor=PANEL), coloraxis_colorbar=dict(title="%"))
    fig.update_xaxes(gridcolor="#253049")
    fig.update_yaxes(gridcolor="#253049")
    return fig

def product_bar(df, metric, title, label):
    data = df.sort_values(metric, ascending=True)
    fig = px.bar(data, x=metric, y="product", orientation="h", title=title,
        labels={metric:label,"product":""}, text_auto=",.2f" if metric=="avg_revenue_per_sale" else ",.0f", color_discrete_sequence=[BLUE])
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_layout(height=440)
    return style(fig)

def revenue_donut(overview, products):
    labels, values = distribution(overview, products)
    fig = go.Figure(go.Pie(labels=labels, values=values, hole=.66, sort=False,
        marker=dict(colors=COLORS), textinfo="percent",
        hovertemplate="%{label}<br>%{value:,} Robux<br>%{percent}<extra></extra>"))
    fig.update_layout(title="Revenue distribution | all reported revenue", height=450,
        legend=dict(orientation="h", y=-.13), annotations=[dict(text=f'{overview["total_revenue"]:,}<br>Robux', x=.5,y=.5,showarrow=False)])
    return style(fig)

def growth_chart(df):
    ordered = df.sort_values("sales_growth_pct")
    fig = go.Figure(go.Bar(x=ordered["sales_growth_pct"], y=ordered["product"], orientation="h",
        marker_color=[GREEN if x>=0 else RED for x in ordered["sales_growth_pct"]],
        text=[f"{x:+.1f}%" for x in ordered["sales_growth_pct"]], textposition="outside", cliponaxis=False))
    fig.update_layout(title="Sales growth | reported comparison", xaxis_title="Change (%)",height=440)
    return style(fig)

def country_map(df):
    fig = px.choropleth(df, locations="iso3", color="percentage", hover_name="country",
        color_continuous_scale=["#29365D","#49A9FF","#8972FF"], range_color=[0,40],
        labels={"percentage":"Miku share (%)"}, title="Miku country distribution | visible countries")
    fig.update_geos(showframe=False, showcoastlines=True, coastlinecolor="#465172",
        showland=True, landcolor="#202A40", bgcolor=BG, projection_type="natural earth")
    fig.update_layout(height=440)
    return style(fig)

def country_bar(df):
    ordered = df.sort_values("percentage")
    fig = px.bar(ordered, x="percentage", y="country", orientation="h",
        labels={"percentage":"Reported share (%)","country":""}, text_auto=".1f",
        title="Miku share by country", color_discrete_sequence=[PURPLE])
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_layout(height=420)
    return style(fig)


