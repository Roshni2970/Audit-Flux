
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import data_loader

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AuditFlux",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------------------------
# LOAD LIVE IPTABLES DATA
# --------------------------------------------------

df = data_loader.get_firewall_data()

# --------------------------------------------------
# THEME
# --------------------------------------------------

st.markdown("""
<style>

.stApp{
    background-color:#020617;

    background-image:
    linear-gradient(
        rgba(255,255,255,0.025) 1px,
        transparent 1px
    ),
    linear-gradient(
        90deg,
        rgba(255,255,255,0.025) 1px,
        transparent 1px
    );

    background-size:80px 40px;
}

.main-title{
    font-size:68px;
    font-weight:900;
    color:#00ff88;
    margin-bottom:0px;
}

.sub-title{
    font-size:24px;
    color:#cbd5e1;
}

.hero{
    background:#0f172a;
    padding:30px;
    border-radius:20px;
    border:1px solid #1e293b;
}

[data-testid="stMetric"]{
    background:#0f172a;
    border:1px solid #1e293b;
    padding:20px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">

<div class="main-title">
🛡️ AuditFlux
</div>

<div class="sub-title">
AI Powered Firewall Audit Platform
</div>

</div>
""", unsafe_allow_html=True)

st.caption(
    f"Live Firewall Snapshot • {datetime.now().strftime('%d %b %Y %H:%M:%S')}"
)

st.divider()
# --------------------------------------------------
# METRICS
# --------------------------------------------------

total_rules = len(df)

allowed = len(
    df[df["target"] == "ACCEPT"]
)

blocked = len(
    df[df["target"] == "DROP"]
)

security_score = 100

if "3389" in df["port"].astype(str).values:
    security_score -= 40

if "22" in df["port"].astype(str).values:
    security_score -= 20

if "80" in df["port"].astype(str).values:
    security_score -= 10

security_score = max(0, security_score)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Firewall Rules",
        total_rules
    )

with c2:
    st.metric(
        "Allowed Rules",
        allowed
    )

with c3:
    st.metric(
        "Blocked Rules",
        blocked
    )

with c4:
    st.metric(
        "Security Score",
        f"{security_score}/100"
    )

st.divider()

# --------------------------------------------------
# CHARTS
# --------------------------------------------------

left, right = st.columns([2,1])

with left:

    st.subheader("Rule Distribution")

    if not df.empty:

        fig = px.pie(
            df,
            names="target",
            hole=0.55
        )

        fig.update_layout(
            paper_bgcolor="#0f172a",
            plot_bgcolor="#0f172a",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

with right:

    st.subheader("Security Gauge")

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=security_score,
            title={
                "text":"Security"
            },
            gauge={
                "axis":{
                    "range":[0,100]
                }
            }
        )
    )

    gauge.update_layout(
        paper_bgcolor="#0f172a",
        font_color="white"
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

# --------------------------------------------------
# LIVE RULES
# --------------------------------------------------

st.subheader("Live Firewall Rules")

st.dataframe(
    df,
    use_container_width=True,
    height=350
)

# --------------------------------------------------
# AI FINDINGS
# --------------------------------------------------

st.subheader("Firewall Brain")

findings = []

ports = df["port"].astype(str).tolist()

if "3389" in ports:
    findings.append(
        (
            "CRITICAL",
            "Remote Desktop Port 3389 exposed."
        )
    )

if "22" in ports:
    findings.append(
        (
            "HIGH",
            "SSH Port 22 exposed."
        )
    )

if "80" in ports:
    findings.append(
        (
            "MEDIUM",
            "HTTP Port 80 exposed."
        )
    )

if findings:

    for level, text in findings:

        if level == "CRITICAL":
            st.error(
                f"{level}: {text}"
            )

        elif level == "HIGH":
            st.warning(
                f"{level}: {text}"
            )

        else:
            st.info(
                f"{level}: {text}"
            )

else:

    st.success(
        "No major risks detected."
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AuditFlux • Live Linux Firewall Auditing"
)
