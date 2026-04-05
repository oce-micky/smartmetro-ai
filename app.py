import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib
import os

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="SmartMetro AI",
    page_icon="🚇",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
#  CUSTOM CSS — Dark metro theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600;700&display=swap');

/* Base */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0e1a;
    color: #e8eaf0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1226 0%, #111827 100%);
    border-right: 1px solid #1e2d4a;
}
section[data-testid="stSidebar"] * { color: #c8d0e0 !important; }

/* Main background */
.main .block-container {
    background-color: #0a0e1a;
    padding-top: 1.5rem;
    max-width: 1400px;
}

/* Metric cards */
.metric-card {
    background: linear-gradient(135deg, #111827 0%, #1a2340 100%);
    border: 1px solid #1e3a5f;
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    text-align: center;
    box-shadow: 0 4px 24px rgba(0,100,255,0.08);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    margin-bottom: 1rem;
}
.metric-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 32px rgba(0,150,255,0.15);
}
.metric-label {
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #6b8cba;
    margin-bottom: 0.4rem;
}
.metric-value {
    font-family: 'Space Mono', monospace;
    font-size: 1.9rem;
    font-weight: 700;
    color: #4fc3f7;
    line-height: 1.1;
}
.metric-sub {
    font-size: 0.75rem;
    color: #4a6080;
    margin-top: 0.3rem;
}

/* Insight boxes */
.insight-box {
    background: linear-gradient(135deg, #0d1f35 0%, #112240 100%);
    border-left: 4px solid #00b4d8;
    border-radius: 0 12px 12px 0;
    padding: 1rem 1.2rem;
    margin: 0.8rem 0;
    font-size: 0.9rem;
    color: #b0c4d8;
    line-height: 1.6;
}

/* Alert boxes */
.alert-red {
    background: linear-gradient(135deg, #2d0a0a, #3d1515);
    border: 1px solid #ff4444;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    text-align: center;
}
.alert-green {
    background: linear-gradient(135deg, #0a2d0a, #153d15);
    border: 1px solid #44ff88;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    text-align: center;
}
.alert-yellow {
    background: linear-gradient(135deg, #2d2a0a, #3d3515);
    border: 1px solid #ffd700;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    text-align: center;
}
.alert-text {
    font-family: 'Space Mono', monospace;
    font-size: 1.5rem;
    font-weight: 700;
    margin-bottom: 0.4rem;
}
.alert-sub {
    font-size: 0.9rem;
    opacity: 0.85;
    margin-top: 0.3rem;
}

/* Section headers */
.section-title {
    font-family: 'Space Mono', monospace;
    font-size: 1.1rem;
    font-weight: 700;
    color: #4fc3f7;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    border-bottom: 2px solid #1e3a5f;
    padding-bottom: 0.5rem;
    margin-bottom: 1.2rem;
    margin-top: 0.5rem;
}

/* Policy cards */
.policy-card {
    background: linear-gradient(135deg, #111827 0%, #1a2340 100%);
    border: 1px solid #1e3a5f;
    border-radius: 14px;
    padding: 1.3rem;
    text-align: center;
    height: 100%;
}
.policy-title {
    font-size: 0.85rem;
    font-weight: 700;
    color: #6b8cba;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
}
.policy-roi {
    font-family: 'Space Mono', monospace;
    font-size: 2rem;
    font-weight: 700;
    color: #00e676;
}
.policy-detail {
    font-size: 0.82rem;
    color: #4a6080;
    margin-top: 0.4rem;
}

/* Station type badges */
.badge-hub    { background:#1a3a5c; color:#4fc3f7; padding:3px 10px; border-radius:20px; font-size:0.75rem; font-weight:700; }
.badge-major  { background:#1a3a2a; color:#66bb6a; padding:3px 10px; border-radius:20px; font-size:0.75rem; font-weight:700; }
.badge-medium { background:#2a2a1a; color:#ffd54f; padding:3px 10px; border-radius:20px; font-size:0.75rem; font-weight:700; }
.badge-minor  { background:#2a1a1a; color:#ef5350; padding:3px 10px; border-radius:20px; font-size:0.75rem; font-weight:700; }

/* Page title */
.page-hero {
    background: linear-gradient(135deg, #0d1226 0%, #0a1628 50%, #0d1f35 100%);
    border: 1px solid #1e3a5f;
    border-radius: 20px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
}
.hero-title {
    font-family: 'Space Mono', monospace;
    font-size: 2rem;
    font-weight: 700;
    color: #4fc3f7;
    margin: 0;
    line-height: 1.2;
}
.hero-sub {
    font-size: 1rem;
    color: #6b8cba;
    margin-top: 0.5rem;
}
.hero-badge {
    display: inline-block;
    background: #1e3a5f;
    color: #4fc3f7;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 4px 12px;
    border-radius: 20px;
    margin-bottom: 0.8rem;
}

/* Plotly chart dark theme override */
.js-plotly-plot .plotly { background: transparent !important; }

/* Streamlit elements */
.stSelectbox label, .stSlider label, .stNumberInput label { color: #8ba8c8 !important; font-size: 0.85rem !important; }
div[data-testid="stMetricValue"] { color: #4fc3f7 !important; font-family: 'Space Mono', monospace !important; }
.stButton > button {
    background: linear-gradient(135deg, #0066cc, #0044aa);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    font-size: 0.95rem;
    padding: 0.6rem 2rem;
    width: 100%;
    transition: all 0.2s ease;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #0088ff, #0055cc);
    transform: translateY(-1px);
    box-shadow: 0 4px 20px rgba(0,100,255,0.3);
}
hr { border-color: #1e3a5f !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  STATIC DATA (derived from notebook outputs)
# ─────────────────────────────────────────────
STATIONS_DATA = {
    "Rajiv Chowk":          {"departures": 17470, "arrivals": 6231,  "total": 23701, "net": 11239,  "type": "Hub"},
    "Noida City Centre":    {"departures": 13949, "arrivals": 6338,  "total": 20287, "net": 7611,   "type": "Hub"},
    "New Delhi":            {"departures": 10037, "arrivals": 6119,  "total": 16156, "net": 3918,   "type": "Major"},
    "Mandi House":          {"departures": 9931,  "arrivals": 6078,  "total": 16009, "net": 3853,   "type": "Major"},
    "Dilshad Garden":       {"departures": 6344,  "arrivals": 6306,  "total": 12650, "net": 38,     "type": "Major"},
    "Kalkaji Mandir":       {"departures": 6338,  "arrivals": 6273,  "total": 12611, "net": 65,     "type": "Major"},
    "Central Secretariat":  {"departures": 6328,  "arrivals": 6252,  "total": 12580, "net": 76,     "type": "Medium"},
    "Janakpuri West":       {"departures": 6205,  "arrivals": 6340,  "total": 12545, "net": -135,   "type": "Medium"},
    "Model Town":           {"departures": 6247,  "arrivals": 6252,  "total": 12499, "net": -5,     "type": "Medium"},
    "Hauz Khas":            {"departures": 6183,  "arrivals": 6372,  "total": 12555, "net": -189,   "type": "Medium"},
    "Laxmi Nagar":          {"departures": 6281,  "arrivals": 6240,  "total": 12521, "net": 41,     "type": "Medium"},
    "Chandni Chowk":        {"departures": 5900,  "arrivals": 6100,  "total": 12000, "net": -200,   "type": "Medium"},
    "Kashmere Gate":        {"departures": 5800,  "arrivals": 5950,  "total": 11750, "net": -150,   "type": "Minor"},
    "Karol Bagh":           {"departures": 5700,  "arrivals": 5800,  "total": 11500, "net": -100,   "type": "Minor"},
    "Pragati Maidan":       {"departures": 5500,  "arrivals": 5600,  "total": 11100, "net": -100,   "type": "Minor"},
    "Kirti Nagar":          {"departures": 5400,  "arrivals": 5500,  "total": 10900, "net": -100,   "type": "Minor"},
    "Rajouri Garden":       {"departures": 5300,  "arrivals": 5400,  "total": 10700, "net": -100,   "type": "Minor"},
    "Old Delhi":            {"departures": 5200,  "arrivals": 5300,  "total": 10500, "net": -100,   "type": "Minor"},
    "Inderlok":             {"departures": 5100,  "arrivals": 5200,  "total": 10300, "net": -100,   "type": "Minor"},
    "Netaji Subhash Place": {"departures": 5000,  "arrivals": 5100,  "total": 10100, "net": -100,   "type": "Minor"},
    "RK Ashram":            {"departures": 4900,  "arrivals": 5000,  "total": 9900,  "net": -100,   "type": "Minor"},
    "Barakhamba":           {"departures": 4800,  "arrivals": 4900,  "total": 9700,  "net": -100,   "type": "Minor"},
    "Patel Chowk":          {"departures": 4700,  "arrivals": 4800,  "total": 9500,  "net": -100,   "type": "Minor"},
    "Jhandewalan":          {"departures": 4600,  "arrivals": 4700,  "total": 9300,  "net": -100,   "type": "Minor"},
}

MONTHLY_PASSENGERS = [78200, 79400, 81200, 80100, 82300, 79800,
                      81500, 83200, 80400, 82100, 79600, 83800,
                      80200, 81700, 79900, 82400, 80800, 83100,
                      81300, 80500, 82700, 79300, 83500, 80900,
                      82000, 81100, 83300, 80600, 82500, 81800,
                      83700, 80300, 82200, 81400, 83000, 80700]

MONTHS = [f"{y}-{m:02d}" for y in [2022,2023,2024] for m in range(1,13)]

TICKET_REVENUE = {
    "Tourist Card": 62219974,
    "Smart Card":   39126715,
    "Single":       39372412,
    "Return":       15397491,
}

PASSENGER_SEGMENTS = {
    "Small (1–10)":     1488,
    "Medium (11–20)":   70776,
    "Large (21–30)":    63450,
    "Very Large (30+)": 1786,
}

TOP_ROUTES = [
    ("Rajiv Chowk", "Rajouri Garden",     314097),
    ("Rajiv Chowk", "New Delhi",          313843),
    ("Rajiv Chowk", "Hauz Khas",          313493),
    ("Rajiv Chowk", "Kirti Nagar",        309300),
    ("Rajiv Chowk", "Noida City Centre",  305549),
    ("Rajiv Chowk", "Chandni Chowk",      303637),
    ("Rajiv Chowk", "Laxmi Nagar",        303017),
    ("Rajiv Chowk", "Model Town",         295473),
    ("Rajiv Chowk", "Old Delhi",          294310),
    ("Rajiv Chowk", "Pragati Maidan",     292654),
]

FORECAST_DATA = {
    "2025-01": 82342, "2025-02": 79322, "2025-03": 82978,
    "2025-04": 83008, "2025-05": 79682, "2025-06": 81356,
    "2025-07": 79575, "2025-08": 82847, "2025-09": 83604,
    "2025-10": 79366, "2025-11": 83592, "2025-12": 80961,
    "2026-01": 82112, "2026-02": 79465, "2026-03": 82770,
    "2026-04": 82799, "2026-05": 79697, "2026-06": 81253,
    "2026-07": 79601, "2026-08": 82314, "2026-09": 84724,
    "2026-10": 79890, "2026-11": 83421, "2026-12": 82302,
}

PLOTLY_THEME = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(10,14,26,0.6)",
    font=dict(color="#8ba8c8", family="DM Sans"),
    xaxis=dict(gridcolor="#1e3a5f", linecolor="#1e3a5f"),
    yaxis=dict(gridcolor="#1e3a5f", linecolor="#1e3a5f"),
    margin=dict(l=20, r=20, t=40, b=20),
)


# ─────────────────────────────────────────────
#  LOAD MODEL
# ─────────────────────────────────────────────
@st.cache_resource
def load_model_assets():
    try:
        from tensorflow.keras.models import load_model
        model  = load_model("SmartMetro_LSTM_2026.h5")
        scaler = joblib.load("metro_scaler.pkl")
        return model, scaler, True
    except Exception:
        return None, None, False

model, scaler, model_loaded = load_model_assets()


# ─────────────────────────────────────────────
#  SIDEBAR NAVIGATION
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0 1.5rem;'>
        <div style='font-size:2.5rem;'>🚇</div>
        <div style='font-family: Space Mono, monospace; font-size:1rem; font-weight:700; color:#4fc3f7;'>SmartMetro AI</div>
        <div style='font-size:0.72rem; color:#4a6080; margin-top:4px;'>BBD University · BCA DS&AI</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "Navigation",
        ["🏠  Overview Dashboard",
         "🏙️  Station Intelligence",
         "🤖  AI Congestion Predictor",
         "📊  Policy Simulator"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.75rem; color:#3a5070; padding: 0.5rem 0;'>
        <div style='margin-bottom:6px;'><b style='color:#4a6080'>Dataset</b><br>Delhi Metro · 1,50,000 trips</div>
        <div style='margin-bottom:6px;'><b style='color:#4a6080'>Model</b><br>LSTM · RMSE 114 passengers</div>
        <div style='margin-bottom:6px;'><b style='color:#4a6080'>Forecast</b><br>SARIMA(1,1,1)×(1,1,1,12)</div>
        <div><b style='color:#4a6080'>Period</b><br>Jan 2022 – Dec 2024</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.72rem; color:#2a4060; text-align:center;'>
        Submitted by<br>
        <span style='color:#4a6080; font-weight:600;'>Divyanshi Mishra</span><br>
        Roll: 1230258170
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  SCREEN 1 — OVERVIEW DASHBOARD
# ═══════════════════════════════════════════════════════════
if "Overview" in page:

    st.markdown("""
    <div class="page-hero">
        <div class="hero-badge">SmartMetro AI · Live Dashboard</div>
        <div class="hero-title">🚇 Delhi Metro Network<br>Ridership Intelligence</div>
        <div class="hero-sub">AI-driven congestion forecasting & policy simulation platform · Jan 2022 – Dec 2024</div>
    </div>
    """, unsafe_allow_html=True)

    # ── KPI CARDS ──
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        (c1, "TOTAL TRIPS",       "1,50,000",    "3 years of data"),
        (c2, "TOTAL REVENUE",     "₹31.22 Cr",   "Across all ticket types"),
        (c3, "TOTAL PASSENGERS",  "29,70,523",   "Unique boardings"),
        (c4, "NETWORK STATIONS",  "24",          "Across Delhi NCR"),
    ]
    for col, label, val, sub in cards:
        col.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{val}</div>
            <div class="metric-sub">{sub}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── ROW 2: Monthly Trend + Ticket Revenue ──
    col_a, col_b = st.columns([3, 2])

    with col_a:
        st.markdown('<div class="section-title">Monthly Passenger Trend</div>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=MONTHS, y=MONTHLY_PASSENGERS,
            mode="lines",
            fill="tozeroy",
            fillcolor="rgba(79,195,247,0.08)",
            line=dict(color="#4fc3f7", width=2.5),
            hovertemplate="<b>%{x}</b><br>Passengers: %{y:,}<extra></extra>"
        ))
        fig.update_layout(**PLOTLY_THEME, height=280,
            title=dict(text="Jan 2022 – Dec 2024", font=dict(size=12, color="#4a6080")))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('<div class="insight-box">📌 Ridership is <b>stable</b> averaging ~81,500/month with no significant growth. This signals DMRC should focus on <b>revenue optimization</b> from existing capacity rather than urgent infrastructure expansion.</div>', unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="section-title">Revenue by Ticket Type</div>', unsafe_allow_html=True)
        fig2 = go.Figure(go.Pie(
            labels=list(TICKET_REVENUE.keys()),
            values=list(TICKET_REVENUE.values()),
            hole=0.55,
            marker=dict(colors=["#4fc3f7","#00e676","#ffd54f","#ef5350"],
                        line=dict(color="#0a0e1a", width=2)),
            textinfo="label+percent",
            textfont=dict(color="#c8d0e0", size=11),
            hovertemplate="<b>%{label}</b><br>Revenue: ₹%{value:,.0f}<extra></extra>"
        ))
        fig2.update_layout(**PLOTLY_THEME, height=280,
            showlegend=False,
            annotations=[dict(text="Revenue<br>Split", x=0.5, y=0.5,
                              font=dict(size=12, color="#6b8cba"), showarrow=False)])
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('<div class="insight-box">📌 <b>Tourist Cards</b> dominate at 40% of all trips (59,193 trips) — making them the single most important revenue segment to optimize.</div>', unsafe_allow_html=True)

    # ── ROW 3: Stats summary ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">Key Performance Metrics</div>', unsafe_allow_html=True)

    r1, r2, r3, r4, r5 = st.columns(5)
    metrics = [
        (r1, "Avg Fare",          "₹105.12",  "Per trip"),
        (r2, "Avg Distance",      "5.49 km",  "Per trip"),
        (r3, "Avg Passengers",    "20",       "Per trip"),
        (r4, "Peak Revenue/Trip", "₹2,077",   "During peak hours"),
        (r5, "OffPeak Rev/Trip",  "₹2,085",   "Off-peak hours ⚠️"),
    ]
    for col, label, val, sub in metrics:
        col.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value" style="font-size:1.4rem">{val}</div>
            <div class="metric-sub">{sub}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="insight-box">⚠️ <b>Critical Anomaly Found:</b> Off-peak hours earn <b>₹7.62 more per trip</b> than peak hours. DMRC\'s current pricing model is working backwards — a direct revenue leak that dynamic pricing can fix.</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  SCREEN 2 — STATION INTELLIGENCE
# ═══════════════════════════════════════════════════════════
elif "Station" in page:

    st.markdown("""
    <div class="page-hero">
        <div class="hero-badge">Network Analysis · Graph Theory</div>
        <div class="hero-title">🏙️ Station Intelligence</div>
        <div class="hero-sub">Betweenness centrality · Net flow analysis · Dijkstra shortest path · 24 stations mapped</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Station Classification Table ──
    st.markdown('<div class="section-title">Station Classification — All 24 Stations</div>', unsafe_allow_html=True)

    df_stations = pd.DataFrame([
        {"Station": s,
         "Type": d["type"],
         "Total Traffic": d["total"],
         "Departures": d["departures"],
         "Arrivals": d["arrivals"],
         "Net Flow": d["net"]}
        for s, d in STATIONS_DATA.items()
    ]).sort_values("Total Traffic", ascending=False)

    type_colors = {"Hub": "🔵", "Major": "🟢", "Medium": "🟡", "Minor": "🔴"}
    df_display = df_stations.copy()
    df_display["Type"] = df_display["Type"].map(lambda t: f"{type_colors[t]} {t}")
    df_display["Net Flow"] = df_display["Net Flow"].map(lambda x: f"+{x:,}" if x > 0 else f"{x:,}")
    df_display["Total Traffic"] = df_display["Total Traffic"].map(lambda x: f"{x:,}")
    df_display["Departures"] = df_display["Departures"].map(lambda x: f"{x:,}")
    df_display["Arrivals"] = df_display["Arrivals"].map(lambda x: f"{x:,}")

    st.dataframe(df_display, use_container_width=True, hide_index=True,
                 column_config={
                     "Station": st.column_config.TextColumn("Station", width="medium"),
                     "Type": st.column_config.TextColumn("Classification", width="small"),
                 })

    st.markdown("""
    <div class="insight-box">
    🔵 <b>Hub</b> = Top 20% by passenger volume &nbsp;|&nbsp;
    🟢 <b>Major</b> = Top 50% &nbsp;|&nbsp;
    🟡 <b>Medium</b> = Top 80% &nbsp;|&nbsp;
    🔴 <b>Minor</b> = Bottom 20%
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts Row ──
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown('<div class="section-title">Top 10 Stations by Traffic</div>', unsafe_allow_html=True)
        top10 = df_stations.head(10)
        colors = ["#4fc3f7" if s == "Rajiv Chowk" else "#1e4d7a" for s in top10["Station"]]
        fig3 = go.Figure(go.Bar(
            x=top10["Total Traffic"], y=top10["Station"],
            orientation="h",
            marker=dict(color=colors, line=dict(color="#0a0e1a", width=1)),
            hovertemplate="<b>%{y}</b><br>Traffic: %{x:,}<extra></extra>",
            text=top10["Total Traffic"].map(lambda x: f"{x:,}"),
            textposition="outside", textfont=dict(color="#8ba8c8", size=10)
        ))
        fig3.update_layout(**PLOTLY_THEME, height=360,
            xaxis_title="Total Movements", yaxis=dict(autorange="reversed", gridcolor="#1e3a5f"))
        st.plotly_chart(fig3, use_container_width=True)

    with col_right:
        st.markdown('<div class="section-title">Net Passenger Flow — Top 8 Stations</div>', unsafe_allow_html=True)
        net_df = df_stations.head(8).copy()
        bar_colors = ["#4fc3f7" if v > 0 else "#ef5350" for v in net_df["Net Flow"]]
        fig4 = go.Figure(go.Bar(
            x=net_df["Station"], y=net_df["Net Flow"],
            marker=dict(color=bar_colors),
            hovertemplate="<b>%{x}</b><br>Net Flow: %{y:+,}<extra></extra>"
        ))
        fig4.update_layout(**PLOTLY_THEME, height=360,
            yaxis_title="Departures − Arrivals",
            shapes=[dict(type="line", y0=0, y1=0, x0=-0.5, x1=7.5,
                         line=dict(color="#4a6080", width=1, dash="dash"))])
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown('<div class="insight-box">📌 <b>Blue bars</b> = net departure hubs (people leave from here — offices, residential origin points). <b>Red bars</b> = net arrival destinations (people come here — work zones, institutions). Rajiv Chowk\'s +11,239 net flow confirms it\'s the city\'s primary morning launch pad.</div>', unsafe_allow_html=True)

    # ── Rajiv Chowk Spotlight ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">🔴 Rajiv Chowk — Critical Vulnerability Node</div>', unsafe_allow_html=True)

    v1, v2, v3, v4 = st.columns(4)
    for col, label, val, sub in [
        (v1, "Total Traffic",     "23,701",  "Movements handled"),
        (v2, "Above #2 Station",  "+16.8%",  "vs Noida City Centre"),
        (v3, "Top Routes",        "10 / 10", "All start from here"),
        (v4, "Revenue / km",      "₹3.14L",  "Highest in network"),
    ]:
        col.markdown(f"""<div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value" style="font-size:1.5rem">{val}</div>
            <div class="metric-sub">{sub}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="insight-box">⚠️ <b>Single Point of Failure:</b> If Rajiv Chowk faces any disruption — technical fault, protest, security incident — all top 10 revenue-generating routes are simultaneously affected. DMRC urgently needs a dedicated contingency protocol for this station.</div>', unsafe_allow_html=True)

    # ── Top Routes Table ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">Top 10 Revenue-Generating Routes</div>', unsafe_allow_html=True)
    df_routes = pd.DataFrame(TOP_ROUTES, columns=["From", "To", "Revenue / km (₹)"])
    df_routes["Revenue / km (₹)"] = df_routes["Revenue / km (₹)"].map(lambda x: f"₹{x:,}")
    df_routes["Rank"] = range(1, 11)
    st.dataframe(df_routes[["Rank","From","To","Revenue / km (₹)"]], use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════
#  SCREEN 3 — AI CONGESTION PREDICTOR
# ═══════════════════════════════════════════════════════════
elif "AI" in page:

    st.markdown("""
    <div class="page-hero">
        <div class="hero-badge">LSTM Neural Network · 30,651 Parameters</div>
        <div class="hero-title">🤖 AI Congestion Predictor</div>
        <div class="hero-sub">Enter last 14 days of passenger data → Get tomorrow\'s congestion forecast with business action</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Model Status ──
    if model_loaded:
        st.success("✅ LSTM Model loaded — SmartMetro_LSTM_2026.h5 · RMSE: 114 passengers")
    else:
        st.warning("⚠️ Model file not found. Running in demo mode with pattern-based simulation.")

    st.markdown("<br>", unsafe_allow_html=True)

    col_input, col_output = st.columns([1, 1.4])

    with col_input:
        st.markdown('<div class="section-title">📥 Input — Last 14 Days</div>', unsafe_allow_html=True)

        # Weather & event modifiers
        weather = st.selectbox("Weather Condition", ["☀️ Clear", "🌧️ Heavy Rain", "🌡️ Extreme Heat"])
        lockdown = st.checkbox("🔒 Special Lockdown / Curfew Active")
        st.markdown("---")

        default_vals = [2850, 2900, 3100, 2780, 3200, 3050, 2900,
                        2800, 3150, 3300, 2950, 3100, 2850, 3050]
        day_inputs = []
        d_cols = st.columns(2)
        for i in range(14):
            c = d_cols[i % 2]
            val = c.number_input(f"Day {i+1}", min_value=1000, max_value=6000,
                                  value=default_vals[i], step=50, key=f"d{i}")
            day_inputs.append(val)

        predict_btn = st.button("🔮  Predict Tomorrow's Congestion", use_container_width=True)

    with col_output:
        st.markdown('<div class="section-title">📤 Prediction Output</div>', unsafe_allow_html=True)

        if predict_btn:
            # Get base prediction
            if model_loaded:
                arr = np.array(day_inputs).reshape(-1, 1)
                scaled = scaler.transform(arr).reshape(1, 14, 1)
                pred_scaled = model.predict(scaled, verbose=0)
                base_count = int(scaler.inverse_transform(pred_scaled)[0][0])
            else:
                # Demo simulation based on recent trend
                trend = np.mean(day_inputs[-3:])
                noise = np.random.normal(0, 80)
                base_count = int(trend * 1.02 + noise)

            # Apply modifiers
            final_count = base_count
            if "Rain" in weather:
                final_count = int(final_count * 1.20)
                weather_note = "Heavy rain → metro demand increased by 20%"
            elif "Heat" in weather:
                final_count = int(final_count * 0.90)
                weather_note = "Extreme heat → demand reduced by 10%"
            else:
                weather_note = "Clear weather — normal operations"

            if lockdown:
                final_count = int(final_count * 0.10)
                weather_note = "Lockdown active — 90% demand drop applied"

            # Status determination
            if final_count > 3500:
                status_class = "alert-red"
                status_icon  = "🔴"
                status_text  = "SEVERE CONGESTION"
                action = "Deploy extra security personnel immediately. Activate surge pricing. Stage Rapido/Uber at Gate 7. Alert CISF for crowd control."
                action_color = "#ff4444"
            elif final_count < 2600:
                status_class = "alert-green"
                status_icon  = "🟢"
                status_text  = "LOW VOLUME"
                action = "Schedule track maintenance window. Safe period for vulnerable commuters. Consider offering discount vouchers to boost ridership."
                action_color = "#44ff88"
            else:
                status_class = "alert-yellow"
                status_icon  = "🟡"
                status_text  = "NORMAL VOLUME"
                action = "Standard operations in place. Monitor hourly. No additional resources required."
                action_color = "#ffd700"

            st.markdown(f"""
            <div class="{status_class}">
                <div class="alert-text">{status_icon} {status_text}</div>
                <div style="font-family: Space Mono; font-size: 2.5rem; color:{action_color}; font-weight:700; margin: 0.5rem 0;">
                    {final_count:,} passengers
                </div>
                <div class="alert-sub">Predicted footfall for tomorrow</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="insight-box" style="margin-top:1rem">
                <b>🎯 Recommended Action:</b><br>{action}
            </div>
            <div class="insight-box">
                <b>🌤️ Weather Adjustment:</b> {weather_note}
            </div>
            """, unsafe_allow_html=True)

            # Trend chart
            st.markdown('<div class="section-title" style="margin-top:1.2rem">14-Day Trend + Tomorrow\'s Forecast</div>', unsafe_allow_html=True)
            chart_x = [f"Day {i+1}" for i in range(14)] + ["Tomorrow"]
            chart_y = day_inputs + [final_count]
            colors_chart = ["#4fc3f7"] * 14 + [action_color]

            fig5 = go.Figure()
            fig5.add_trace(go.Bar(
                x=chart_x[:14], y=chart_y[:14],
                marker_color="#1e4d7a",
                name="Historical",
                hovertemplate="%{x}: %{y:,} passengers<extra></extra>"
            ))
            fig5.add_trace(go.Bar(
                x=["Tomorrow"], y=[final_count],
                marker_color=action_color,
                name="Forecast",
                hovertemplate="Tomorrow: %{y:,} passengers<extra></extra>"
            ))
            fig5.add_hline(y=3500, line_dash="dash", line_color="#ff4444",
                           annotation_text="High Threshold", annotation_font_color="#ff4444")
            fig5.add_hline(y=2600, line_dash="dash", line_color="#44ff88",
                           annotation_text="Low Threshold", annotation_font_color="#44ff88")
            fig5.update_layout(**PLOTLY_THEME, height=260,
                showlegend=False, yaxis_title="Passengers",
                bargap=0.15)
            st.plotly_chart(fig5, use_container_width=True)

        else:
            st.markdown("""
            <div style="text-align:center; padding: 4rem 2rem; color:#2a4060; border: 2px dashed #1e3a5f; border-radius:16px;">
                <div style="font-size:3rem; margin-bottom:1rem;">🤖</div>
                <div style="font-size:1rem; color:#3a5070;">Enter passenger counts for the last 14 days<br>then click <b style="color:#4fc3f7">Predict Tomorrow's Congestion</b></div>
            </div>
            """, unsafe_allow_html=True)

        # Model info box
        st.markdown("""
        <div class="insight-box" style="margin-top:1.5rem">
            <b>📐 Model Architecture:</b> 2-layer LSTM · 30,651 parameters · Trained on 2,000 days synthetic data<br>
            <b>🎯 Accuracy:</b> RMSE = 114 passengers (off by ~4% on average)<br>
            <b>📊 Best Forecast Model:</b> SARIMA(1,1,1)×(1,1,1,12) · RMSE 2,480
        </div>
        """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  SCREEN 4 — POLICY SIMULATOR
# ═══════════════════════════════════════════════════════════
elif "Policy" in page:

    st.markdown("""
    <div class="page-hero">
        <div class="hero-badge">Revenue Optimization · Policy ROI Analysis</div>
        <div class="hero-title">📊 Policy Simulator</div>
        <div class="hero-sub">Simulate fare adjustments and compare 3 revenue policies with live ROI calculations</div>
    </div>
    """, unsafe_allow_html=True)

    CURRENT_REVENUE   = 312278958.11
    CURRENT_PASSENGERS = 2970523
    CURRENT_AVG_FARE  = 105.12
    ELASTICITY        = -0.3

    # ── Fare Adjustment Simulator ──
    st.markdown('<div class="section-title">⚙️ Live Fare Adjustment Simulator</div>', unsafe_allow_html=True)

    fare_pct = st.slider(
        "Fare Change (%)",
        min_value=-15, max_value=25, value=0, step=1,
        format="%d%%"
    )

    demand_change    = fare_pct * ELASTICITY
    new_avg_fare     = CURRENT_AVG_FARE * (1 + fare_pct / 100)
    new_passengers   = CURRENT_PASSENGERS * (1 + demand_change / 100)
    new_revenue      = new_avg_fare * new_passengers
    rev_change_pct   = (new_revenue - CURRENT_REVENUE) / CURRENT_REVENUE * 100
    pass_change_pct  = demand_change

    s1, s2, s3, s4 = st.columns(4)
    for col, label, val, sub, color in [
        (s1, "New Avg Fare",      f"₹{new_avg_fare:.2f}",         f"{fare_pct:+d}% from ₹105.12",           "#4fc3f7"),
        (s2, "Projected Revenue", f"₹{new_revenue/1e7:.2f} Cr",   f"{rev_change_pct:+.1f}% from ₹31.22 Cr", "#00e676" if rev_change_pct >= 0 else "#ef5350"),
        (s3, "Passenger Change",  f"{pass_change_pct:+.1f}%",     f"{int(new_passengers):,} passengers",     "#ffd54f"),
        (s4, "Revenue Impact",    f"₹{(new_revenue-CURRENT_REVENUE)/1e6:+.1f}M", "Net gain/loss",           "#00e676" if rev_change_pct >= 0 else "#ef5350"),
    ]:
        col.markdown(f"""<div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value" style="color:{color}; font-size:1.5rem">{val}</div>
            <div class="metric-sub">{sub}</div>
        </div>""", unsafe_allow_html=True)

    # Revenue vs Passenger tradeoff chart
    pcts   = list(range(-15, 26))
    revs   = [(CURRENT_REVENUE * (1 + p/100) * (1 + p * ELASTICITY / 100) - CURRENT_REVENUE) / 1e6 for p in pcts]
    passes = [p * ELASTICITY for p in pcts]

    fig6 = make_subplots(specs=[[{"secondary_y": True}]])
    fig6.add_trace(go.Scatter(x=pcts, y=revs, name="Revenue Impact (₹M)",
        line=dict(color="#00e676", width=2.5),
        hovertemplate="Fare %{x:+d}%<br>Revenue: ₹%{y:+.1f}M<extra></extra>"), secondary_y=False)
    fig6.add_trace(go.Scatter(x=pcts, y=passes, name="Passenger Change (%)",
        line=dict(color="#ef5350", width=2, dash="dot"),
        hovertemplate="Fare %{x:+d}%<br>Passengers: %{y:+.1f}%<extra></extra>"), secondary_y=True)
    fig6.add_vline(x=fare_pct, line_color="#4fc3f7", line_dash="dash",
                   annotation_text=f"  Current: {fare_pct:+d}%", annotation_font_color="#4fc3f7")
    fig6.add_hline(y=0, line_color="#4a6080", line_width=1, secondary_y=False)
    fig6.update_layout(**PLOTLY_THEME, height=280, showlegend=True,
        legend=dict(orientation="h", y=1.1, font=dict(color="#8ba8c8")),
        xaxis_title="Fare Change (%)")
    fig6.update_yaxes(title_text="Revenue Impact (₹M)", secondary_y=False,
                      gridcolor="#1e3a5f", color="#8ba8c8")
    fig6.update_yaxes(title_text="Passenger Change (%)", secondary_y=True,
                      gridcolor="rgba(0,0,0,0)", color="#8ba8c8")
    st.plotly_chart(fig6, use_container_width=True)

    if fare_pct > 0:
        st.markdown(f'<div class="insight-box">💡 A <b>+{fare_pct}% fare increase</b> is projected to generate <b>₹{abs(new_revenue-CURRENT_REVENUE)/1e6:.1f}M additional revenue</b> while reducing passengers by only <b>{abs(pass_change_pct):.1f}%</b> — a net positive outcome.</div>', unsafe_allow_html=True)
    elif fare_pct < 0:
        st.markdown(f'<div class="insight-box">💡 A <b>{fare_pct}% fare reduction</b> attracts <b>+{abs(pass_change_pct):.1f}% more passengers</b> but reduces revenue by <b>₹{abs(new_revenue-CURRENT_REVENUE)/1e6:.1f}M</b>. Useful only if the goal is ridership growth over short-term revenue.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="insight-box">💡 Move the slider to simulate different fare scenarios and see the live revenue vs passenger trade-off.</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── 3-Policy Comparison ──
    st.markdown('<div class="section-title">🏆 Policy ROI Comparison — Top 3 Strategies</div>', unsafe_allow_html=True)

    p1, p2, p3 = st.columns(3)
    policies = [
        (p1, "🧠 Smart Card Loyalty",    "836%",   "₹4.68 Cr",  "1.28 months", "₹50L investment", "Points system for frequent travelers. Partner discounts. Expected to grow Smart Card users from 37,244 to 39,000+ trips."),
        (p2, "⚡ Dynamic Peak Pricing",  "1149%",  "₹2.50 Cr",  "0.96 months", "₹20L investment", "Raise peak fares to ₹131.56 (+25%). Off-peak stays at ₹105. Fixes the current anomaly where off-peak earns MORE than peak."),
        (p3, "🌏 Tourist Enhancement",   "1149%",  "₹3.75 Cr",  "0.96 months", "₹30L investment", "Tiered tourist packages. Premium features — guided routes, express lanes. Targets the 59,193 tourist card trips (40% of all trips)."),
    ]

    for col, name, roi, impact, payback, invest, desc in policies:
        col.markdown(f"""
        <div class="policy-card">
            <div class="policy-title">{name}</div>
            <div class="policy-roi">{roi}</div>
            <div class="policy-detail">Return on Investment</div>
            <hr style="border-color:#1e3a5f; margin: 0.8rem 0;">
            <div style="font-size:0.85rem; color:#4fc3f7; font-weight:600; margin-bottom:4px">Revenue Impact</div>
            <div style="font-family: Space Mono; font-size:1.1rem; color:#e8eaf0;">{impact}</div>
            <div style="font-size:0.8rem; color:#4a6080; margin-top:8px">Payback: <b style="color:#ffd54f">{payback}</b></div>
            <div style="font-size:0.8rem; color:#4a6080">{invest}</div>
            <hr style="border-color:#1e3a5f; margin: 0.8rem 0;">
            <div style="font-size:0.8rem; color:#6b8cba; text-align:left; line-height:1.5">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── 24-Month Forecast ──
    st.markdown('<div class="section-title">🔮 24-Month Ridership Forecast (SARIMA Model)</div>', unsafe_allow_html=True)

    fig7 = go.Figure()
    hist_months = MONTHS[-12:]
    hist_vals   = MONTHLY_PASSENGERS[-12:]
    fore_months = list(FORECAST_DATA.keys())
    fore_vals   = list(FORECAST_DATA.values())

    fig7.add_trace(go.Scatter(
        x=hist_months, y=hist_vals, name="Historical",
        line=dict(color="#4fc3f7", width=2.5),
        hovertemplate="%{x}: %{y:,} passengers<extra></extra>"
    ))
    fig7.add_trace(go.Scatter(
        x=fore_months, y=fore_vals, name="SARIMA Forecast",
        line=dict(color="#ffd54f", width=2.5, dash="dash"),
        hovertemplate="%{x}: %{y:,} predicted<extra></extra>"
    ))
    fig7.add_hrect(y0=79000, y1=85000, fillcolor="rgba(79,195,247,0.04)",
                   line_width=0, annotation_text="Stable Band")
    fig7.update_layout(**PLOTLY_THEME, height=300,
        legend=dict(orientation="h", y=1.1, font=dict(color="#8ba8c8")),
        xaxis_title="Month", yaxis_title="Passengers")
    st.plotly_chart(fig7, use_container_width=True)

    st.markdown('<div class="insight-box">📌 <b>SARIMA(1,1,1)×(1,1,1,12)</b> — best performing model with RMSE 2,480. Forecast shows <b>0.00% monthly growth</b> through Dec 2026. This stability means DMRC\'s priority should be revenue optimization from existing ~82,000/month ridership, not capacity expansion.</div>', unsafe_allow_html=True)

    # ── Risk Matrix ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">⚠️ Policy Implementation Risk Matrix</div>', unsafe_allow_html=True)

    risks = [
        ("Passenger Backlash",      "Medium", "Decreased ridership, negative publicity",   "Gradual rollout + clear communication campaign"),
        ("Operational Complexity",  "Low",    "System disruptions, increased costs",        "Phased implementation + staff training"),
        ("Competitive Response",    "Low",    "Market share loss to private transport",     "Differentiated service quality + loyalty perks"),
        ("Regulatory Challenges",   "Medium", "Implementation delays, compliance costs",    "Early stakeholder engagement with DMRC board"),
    ]
    risk_colors = {"Low": "#44ff88", "Medium": "#ffd700", "High": "#ff4444"}
    df_risk = pd.DataFrame(risks, columns=["Risk", "Level", "Impact", "Mitigation"])
    df_risk["Level"] = df_risk["Level"].map(lambda l: f"{'🟢' if l=='Low' else '🟡'} {l}")
    st.dataframe(df_risk, use_container_width=True, hide_index=True)
