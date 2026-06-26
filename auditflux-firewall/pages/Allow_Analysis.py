id="z8qk2p"
import streamlit as st
import plotly.express as px
import data_loader

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Allow Analysis",
    layout="wide"
)

# ==================================================
# CSS (CONSISTENT AUDITFLUX STYLE)
# ==================================================

st.markdown("""
<style>

.main-header{
    background:#162235;
    padding:35px;
    border-radius:20px;
    border:1px solid #334155;
    margin-bottom:25px;
}

.main-title{
    font-size:62px;
    font-weight:900;
    color:#00ff88;
    margin-bottom:0px;
}

.sub-title{
    font-size:26px;
    color:#cbd5e1;
}

h1,h2,h3{
    color:#00ff88 !important;
}

h2{
    font-size:34px !important;
}

h3{
    font-size:30px !important;
}

[data-testid="stMetric"]{
    background:#162235;
    border:1px solid #334155;
    border-radius:18px;
    padding:28px;
}

[data-testid="stMetricValue"]{
    font-size:46px;
    font-weight:700;
}

[data-testid="stMetricLabel"]{
    font-size:20px;
}

[data-testid="stDataFrame"]{
    border:1px solid #334155;
    border-radius:18px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# LOAD DATA
# ==================================================

df = data_loader.get_firewall_data()

allow_df = df[df["target"] == "ACCEPT"]

# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="main-header">

<div class="main-title">
ALLOW ANALYSIS
</div>

<div class="sub-title">
Firewall Exposure and Allowed Traffic Overview
</div>

</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================================
# EMPTY CHECK
# ==================================================

if allow_df.empty:
    st.success("No allowed firewall rules detected.")
    st.stop()

# ==================================================
# KPI METRICS
# ==================================================

total_allowed = len(allow_df)

unique_ports = (
    allow_df["port"]
    .astype(str)
    .nunique()
)

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Allowed Rules", total_allowed)

with c2:
    st.metric("Open Ports", unique_ports)

with c3:
    st.metric("Exposure Level", "ACTIVE")

st.divider()

# ==================================================
# SUMMARY
# ==================================================

st.subheader("Exposure Summary")

st.info(
    f"""
AuditFlux detected **{total_allowed} allowed firewall rules**.

These rules define which services are reachable.

Currently **{unique_ports} unique ports**
are exposed through firewall policies.
"""
)

st.divider()

# ==================================================
# PORT DISTRIBUTION
# ==================================================

st.subheader("Allowed Service Distribution")

port_data = (
    allow_df["port"]
    .astype(str)
    .value_counts()
    .reset_index()
)

port_data.columns = ["Port", "Count"]

fig = px.bar(
    port_data,
    x="Port",
    y="Count",
    title="Open Firewall Services"
)

fig.update_layout(
    paper_bgcolor="#162235",
    plot_bgcolor="#162235",
    font_color="white"
)

st.plotly_chart(fig, use_container_width=True)

# ==================================================
# EXPOSURE INSIGHTS
# ==================================================

st.subheader("Exposure Insights")

ports = allow_df["port"].astype(str).tolist()

if "22" in ports:
    st.warning("SSH (22) is open. Ensure key-based authentication is enabled.")

if "3389" in ports:
    st.error("RDP (3389) is exposed. High security risk detected.")

if "80" in ports:
    st.info("HTTP (80) is open. Consider upgrading to HTTPS.")

if "443" in ports:
    st.success("HTTPS (443) is active and secure.")

if "23" in ports:
    st.error("Telnet (23) is open. This is highly insecure.")

# ==================================================
# RULE TABLE
# ==================================================

st.subheader("Allowed Firewall Rules")

st.dataframe(
    allow_df,
    use_container_width=True,
    height=450
)

# ==================================================
# RECOMMENDATIONS
# ==================================================

st.subheader("Recommendations")

st.warning(
"""
Reduce exposed services wherever possible.

Follow least privilege principle for firewall rules.

Prefer secure protocols like SSH and HTTPS,
and disable legacy services such as Telnet.
"""
)

