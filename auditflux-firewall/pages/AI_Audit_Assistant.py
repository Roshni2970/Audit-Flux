id="ai_assist_01"
import streamlit as st
import data_loader

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="AI Audit Assistant",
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

.card{
    background:#162235;
    border:1px solid #334155;
    border-radius:18px;
    padding:25px;
    margin-bottom:15px;
}

.risk-high{
    color:#ff4d4d;
    font-weight:700;
}

.risk-medium{
    color:#facc15;
    font-weight:700;
}

.risk-low{
    color:#00ff88;
    font-weight:700;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# LOAD DATA
# ==================================================

df = data_loader.get_firewall_data()

if df.empty:
    st.warning("No firewall data available")
    st.stop()

# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="main-header">

<div class="main-title">
AI AUDIT ASSISTANT
</div>

<div class="sub-title">
Firewall Risk Analysis and Security Recommendations Engine
</div>

</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================================
# AI ANALYSIS ENGINE (RULE BASED)
# ==================================================

ports = df["port"].astype(str).tolist()
allowed = df[df["target"] == "ACCEPT"]
blocked = df[df["target"] == "DROP"]

# ==================================================
# SUMMARY
# ==================================================

st.subheader("Security Intelligence Summary")

st.info(
f"""
The AI Audit Assistant analyzed **{len(df)} firewall rules**.

It identified:
- {len(allowed)} allowed rules
- {len(blocked)} blocked rules

The system evaluates exposed services and classifies risk levels
based on known attack surfaces.
"""
)

st.divider()

# ==================================================
# RISK ANALYSIS
# ==================================================

st.subheader("Risk Findings")

found_risk = False

# HIGH RISK
if "3389" in ports:
    found_risk = True
    st.markdown("""
    <div class="card">
        <div class="risk-high">CRITICAL RISK</div>
        Remote Desktop Protocol (RDP - 3389) is exposed.<br>
        <b>Reason:</b> Frequently targeted by brute force attacks and ransomware.<br>
        <b>Impact:</b> Full system compromise risk.<br>
        <b>Recommendation:</b> Disable or restrict via VPN / IP whitelist.
    </div>
    """, unsafe_allow_html=True)

# HIGH RISK SSH
if "22" in ports:
    found_risk = True
    st.markdown("""
    <div class="card">
        <div class="risk-high">HIGH RISK</div>
        SSH (22) is accessible.<br>
        <b>Reason:</b> Common brute-force target for attackers.<br>
        <b>Impact:</b> Unauthorized server access risk.<br>
        <b>Recommendation:</b> Use key-based authentication and restrict IPs.
    </div>
    """, unsafe_allow_html=True)

# MEDIUM RISK HTTP
if "80" in ports:
    found_risk = True
    st.markdown("""
    <div class="card">
        <div class="risk-medium">MEDIUM RISK</div>
        HTTP (80) is open.<br>
        <b>Reason:</b> Unencrypted traffic.<br>
        <b>Impact:</b> Data interception and MITM attacks.<br>
        <b>Recommendation:</b> Upgrade to HTTPS (443).
    </div>
    """, unsafe_allow_html=True)

# LOW RISK HTTPS
if "443" in ports:
    st.markdown("""
    <div class="card">
        <div class="risk-low">LOW RISK / SAFE</div>
        HTTPS (443) is enabled.<br>
        <b>Reason:</b> Encrypted communication channel.<br>
        <b>Impact:</b> Secure data transmission.<br>
        <b>Recommendation:</b> Ensure valid TLS certificates.
    </div>
    """, unsafe_allow_html=True)

# ==================================================
# NO ISSUES
# ==================================================

if not found_risk:
    st.success("No major firewall risks detected in current configuration.")

# ==================================================
# AI RECOMMENDATIONS ENGINE
# ==================================================

st.divider()

st.subheader("AI Recommendations")

recommendations = []

if "3389" in ports:
    recommendations.append("Disable RDP or restrict it to internal networks only.")

if "22" in ports:
    recommendations.append("Enable SSH key authentication and disable password login.")

if "80" in ports:
    recommendations.append("Redirect HTTP traffic to HTTPS for encryption.")

if "23" in ports:
    recommendations.append("Remove Telnet services immediately due to high risk.")

if recommendations:

    for r in recommendations:
        st.warning(r)

else:
    st.success("Firewall configuration follows best practices.")

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "AI Audit Assistant • Rule-based Security Intelligence Engine"
)
