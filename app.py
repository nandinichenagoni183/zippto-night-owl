from pathlib import Path
import json
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl", page_icon="🦉", layout="wide")

NAVY = "#10172A"
PANEL = "#18243A"
GOLD = "#D4AF37"
BLUE = "#168BFA"
DARK_BLUE = "#2336A8"

st.markdown(f"""
<style>
.stApp {{background: {NAVY}; color: #F7F8FA;}}
[data-testid="stHeader"] {{background: rgba(16,23,42,0);}}
.block-container {{padding-top: 1.5rem; max-width: 1500px;}}
[data-testid="stMetric"] {{background: {PANEL}; border: 1px solid #34425c; padding: 15px 18px; border-radius: 12px;}}
[data-testid="stMetricLabel"] p {{color: #c8d1df !important;}}
[data-testid="stMetricValue"] {{color: #ffffff !important;}}
h1,h2,h3 {{color: #f5df8b !important;}}
.small-note {{color:#c5ccda;font-size:0.88rem;}}
</style>
""", unsafe_allow_html=True)

DATA = Path(__file__).parent / "data"

@st.cache_data(show_spinner="Cleaning order data and preparing dashboard…")
def load_data():
    orders = pd.read_csv(DATA / "orders.csv", low_memory=False)
    rider_cost = pd.read_csv(DATA / "cost_rider_by_hour.csv")
    with open(DATA / "cost_sheet.json", encoding="utf-8") as f:
        costs = json.load(f)

    # Match the challenge notebook's cleaning sequence.
    orders = orders.drop_duplicates().copy()
    city_map = {
        "mumbai": "Mumbai", "bombay": "Mumbai",
        "bengaluru": "Bengaluru", "bangalore": "Bengaluru", "blr": "Bengaluru",
        "gurugram": "Gurugram", "gurgaon": "Gurugram",
        "hyderabad": "Hyderabad", "hyd": "Hyderabad",
    }
    orders["city"] = orders["city"].astype("string").str.strip().str.lower().map(city_map)

    app_mask = orders["source_system"].eq("app")
    legacy_mask = orders["source_system"].eq("legacy_pos")
    app_time = pd.to_datetime(orders.loc[app_mask, "created_at"], format="mixed").dt.tz_localize("Asia/Kolkata")
    legacy_time = pd.to_datetime(orders.loc[legacy_mask, "created_at"], format="mixed", utc=True).dt.tz_convert("Asia/Kolkata")
    orders["created_at_ist"] = pd.Series(index=orders.index, dtype="object")
    orders.loc[app_mask, "created_at_ist"] = app_time
    orders.loc[legacy_mask, "created_at_ist"] = legacy_time
    orders["created_at_ist"] = pd.to_datetime(orders["created_at_ist"], utc=True).dt.tz_convert("Asia/Kolkata")

    # Remaining repeated IDs are mirrored copies after timestamp/city normalization.
    orders = orders.drop_duplicates(subset="order_id", keep="first").copy()
    orders = orders[orders["is_test"].eq(False)].copy()
    orders["hour"] = orders["created_at_ist"].dt.hour
    orders["time_period"] = orders["hour"].between(0, 3).map({True: "Night", False: "Day"})
    orders["date"] = orders["created_at_ist"].dt.date
    orders["since_launch"] = orders["created_at_ist"] >= pd.Timestamp("2026-09-28", tz="Asia/Kolkata")
    orders = orders.merge(rider_cost, on="hour", how="left")
    orders["net_revenue"] = costs["gross_margin_on_goods"] * (orders["gmv"] - orders["discount"]) + orders["delivery_fee"]
    orders["contribution_before_store_cost"] = (
        orders["net_revenue"] - orders["rider_cost_per_order"] - costs["packaging_cost_per_order"]
    )
    return orders, costs

try:
    df, costs = load_data()
except Exception as exc:
    st.error(f"Could not load the project data: {exc}")
    st.info("Confirm that data/orders.csv, data/cost_rider_by_hour.csv and data/cost_sheet.json are present in the repository.")
    st.stop()

st.markdown("<h1 style='text-align:center;margin-bottom:0'>🦉 ZIPPTO NIGHT OWL</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#D4AF37;font-size:1.15rem;margin-top:0'>NIGHT DELIVERY PERFORMANCE DASHBOARD</p>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#c5ccda'>Night window: 00:00–04:00 IST · Night delivery launch: 28 Sep 2026</p>", unsafe_allow_html=True)

# Sidebar filters
st.sidebar.title("Dashboard filters")
city_options = ["All cities"] + sorted(df["city"].dropna().unique().tolist())
city_choice = st.sidebar.selectbox("City", city_options)
min_date = df["date"].min()
max_date = df["date"].max()
date_range = st.sidebar.date_input("Date range (IST)", value=(min_date, max_date), min_value=min_date, max_value=max_date)
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = df[(df["date"] >= start_date) & (df["date"] <= end_date)].copy()
if city_choice != "All cities":
    filtered = filtered[filtered["city"] == city_choice]

# Order/AOV KPIs use delivered, non-test orders, consistent with the brief.
delivered = filtered[filtered["status"].eq("DELIVERED")].copy()
day = delivered[delivered["time_period"].eq("Day")]
night = delivered[delivered["time_period"].eq("Night")]
day_orders, night_orders = len(day), len(night)
day_aov = day["gmv"].mean() if day_orders else 0
night_aov = night["gmv"].mean() if night_orders else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("DAY ORDERS", f"{day_orders:,}")
c2.metric("NIGHT ORDERS", f"{night_orders:,}")
c3.metric("DAY AOV", f"₹{day_aov:,.2f}")
c4.metric("NIGHT AOV", f"₹{night_aov:,.2f}")

left, right = st.columns([1.35, 1])
with left:
    st.subheader("Day vs Night order volume")
    volume = pd.DataFrame({"Period": ["Day", "Night"], "Orders": [day_orders, night_orders]})
    fig = px.bar(volume, x="Period", y="Orders", text_auto=",", color="Period", color_discrete_map={"Day": BLUE, "Night": DARK_BLUE})
    fig.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL, showlegend=False, margin=dict(l=20,r=20,t=20,b=20), font_color="white")
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Day vs Night order share")
    share = pd.DataFrame({"Period": ["Day", "Night"], "Orders": [day_orders, night_orders]})
    fig2 = px.pie(share, names="Period", values="Orders", hole=.62, color="Period", color_discrete_map={"Day": BLUE, "Night": DARK_BLUE})
    fig2.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL, margin=dict(l=10,r=10,t=20,b=10), legend_title_text="")
    st.plotly_chart(fig2, use_container_width=True)

left2, right2 = st.columns(2)
with left2:
    st.subheader("Average order value")
    aov = pd.DataFrame({"Period": ["Day", "Night"], "AOV (₹)": [day_aov, night_aov]})
    fig3 = px.bar(aov, x="Period", y="AOV (₹)", text_auto=".2f", color="Period", color_discrete_map={"Day": BLUE, "Night": DARK_BLUE})
    fig3.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL, showlegend=False, margin=dict(l=20,r=20,t=20,b=20), font_color="white")
    st.plotly_chart(fig3, use_container_width=True)
with right2:
    st.subheader("On-time delivery")
    ontime = delivered.copy()
    ontime["on_time"] = ontime["delivered_minutes"] <= ontime["promised_minutes"]
    ot = ontime.groupby("time_period", as_index=False)["on_time"].mean()
    if not ot.empty:
        ot["On-time %"] = ot["on_time"] * 100
        fig4 = px.bar(ot, x="time_period", y="On-time %", text_auto=".1f", color="time_period", color_discrete_map={"Day": BLUE, "Night": DARK_BLUE})
        fig4.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL, showlegend=False, margin=dict(l=20,r=20,t=20,b=20), font_color="white", yaxis_range=[0,100])
        st.plotly_chart(fig4, use_container_width=True)
    else:
        st.info("No delivered orders in the selected range.")

st.subheader("Night delivery cost analysis")
# Contribution before store overhead is shown separately to avoid implying full CM.
night_variable = night["contribution_before_store_cost"].mean() if night_orders else 0
day_variable = day["contribution_before_store_cost"].mean() if day_orders else 0
m1,m2,m3 = st.columns(3)
m1.metric("Night variable contribution / order", f"₹{night_variable:,.2f}")
m2.metric("Day variable contribution / order", f"₹{day_variable:,.2f}")
m3.metric("Night rider cost / order", f"₹{night['rider_cost_per_order'].mean():,.2f}" if night_orders else "—")
st.caption("Variable contribution = 22% × (GMV − discount) + delivery fee − rider cost − packaging. It excludes allocated night-store overhead; it is not the full contribution margin.")

st.subheader("City performance")
city_summary = delivered.groupby(["city", "time_period"], as_index=False).agg(Orders=("order_id", "count"), AOV=("gmv", "mean"))
if not city_summary.empty:
    st.dataframe(city_summary, use_container_width=True, hide_index=True)
else:
    st.info("No records match the selected filters.")

with st.expander("Definitions and data quality"):
    st.markdown("- Night = orders placed from 00:00 through 03:59 IST.\n- Since launch = 28 Sep 2026 onward.\n- KPI order counts and AOV use delivered, non-test orders after duplicate cleanup.\n- City names are standardized; timestamps are converted to IST by source system.\n- The contribution measure above excludes night-store overhead, which is why it is labelled variable contribution.")
    st.write(f"Rows after cleaning: {len(df):,} · Filtered rows: {len(filtered):,} · Delivered filtered orders: {len(delivered):,}")

st.markdown("<hr><p style='text-align:center;color:#D4AF37'>ZIPTTO NIGHT OWL | NIGHT DELIVERY ANALYTICS | 2026</p>", unsafe_allow_html=True)
