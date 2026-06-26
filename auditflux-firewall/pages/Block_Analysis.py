
import streamlit as st
import plotly.express as px
import data_loader

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Block Analysis",
    layout="wide"
)

# ==================================================
# CUSTOM CSS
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
    letter-spacing:1px;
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
# LOAD LIVE DATA
# ==================================================

df = data_loader.get_firewall_data()

blocked_df = df[
    df["target"].isin(["DROP", "REJECT"])
]

# ==================================================
# PAGE HEADER
# ==================================================

st.markdown("""
<div class="main-header">

<div class="main-title">
BLOCK ANALYSIS
</div>

<div class="sub-title">
Firewall Protection and Traffic Restriction Analysis
</div>

</div>
""", unsafe_allow_html=True)

# ==================================================
# EMPTY CHECK
# ==================================================

if blocked_df.empty:
    st.success("No blocking rules detected.")
    st.stop()

# ==================================================
# KPI SECTION
# ==================================================

total_blocked = len(blocked_df)

blocked_ports = (
    blocked_df["port"]
    .astype(str)
    .nunique()
)

protection_score = min(
    100,
    50 + (total_blocked * 10)
)

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "Blocked Rules",
        total_blocked
    )

with c2:
    st.metric(
        "Restricted Ports",
        blocked_ports
    )

with c3:
    st.metric(
        "Protection Score",
        f"{protection_score}/100"
    )

st.divider()

# ==================================================
# SUMMARY
# ==================================================

st.subheader("Protection Summary")

st.info(
    f"""
AuditFlux identified **{total_blocked} active blocking rules**.

These controls reduce the firewall attack surface by preventing
unauthorized or unnecessary network traffic from reaching services.

The firewall currently restricts **{blocked_ports} unique ports**
using DROP or REJECT actions.
"""
)

st.divider()

# ==================================================
# VISUAL ANALYTICS
# ==================================================

left, right = st.columns([2,1])

with left:

    st.subheader("Blocked Service Distribution")

    port_data = (
        blocked_df["port"]
        .astype(str)
        .value_counts()
        .reset_index()
    )

    port_data.columns = [
        "Port",
        "Count"
    ]

    fig = px.bar(
        port_data,
        x="Port",
        y="Count",
        title="Blocked Ports"
    )

    fig.update_layout(
        paper_bgcolor="#162235",
        plot_bgcolor="#162235",
        font_color="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("Protection Overview")

    st.metric(
        "Protection Level",
        "High"
    )

    st.metric(
        "Firewall Status",
        "Active"
    )

# ==================================================
# THREAT INSIGHTS
# ==================================================

st.subheader("Threat Insights")

ports = blocked_df["port"].astype(str).tolist()

if "23" in ports:
    st.success(
        "Telnet traffic is restricted. Legacy remote administration exposure is reduced."
    )

if "3389" in ports:
    st.success(
        "Remote Desktop access is restricted by firewall policy."
    )

if "22" in ports:
    st.info(
        "SSH traffic restrictions detected."
    )

if "N/A" in ports:
    st.info(
        "General protocol filtering rules are present."
    )

# ==================================================
# RULE INVENTORY
# ==================================================

st.subheader("Firewall Rule Inventory")

st.dataframe(
    blocked_df,
    use_container_width=True,
    height=450
)

# ==================================================
# RECOMMENDATIONS
# ==================================================

st.subheader("Recommendations")

st.warning(
    """
Review blocked services periodically to ensure firewall policies remain
aligned with organizational security requirements.

Retain restrictions on unnecessary services and document policy changes
through the Version History module.
"""
)
