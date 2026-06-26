id="log_full_01"
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import data_loader

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Log Analysis",
    layout="wide"
)

# ==================================================
# CSS (SOC STYLE)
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
}

.sub-title{
    font-size:26px;
    color:#cbd5e1;
}

h1,h2,h3{
    color:#00ff88 !important;
}

h2{font-size:34px !important;}
h3{font-size:30px !important;}

.section-box{
    background:#0f172a;
    border:1px solid #334155;
    padding:18px;
    border-radius:12px;
    margin-bottom:10px;
    font-family:monospace;
}

.bad{color:#ff4d4d;font-weight:700;}
.warn{color:#facc15;font-weight:700;}
.good{color:#00ff88;font-weight:700;}

</style>
""", unsafe_allow_html=True)

# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="main-header">

<div class="main-title">
LOG ANALYSIS
</div>

<div class="sub-title">
Firewall Logs + Live IPTables Rule Correlation Engine
</div>

</div>
""", unsafe_allow_html=True)

# ==================================================
# LOAD LIVE IPTABLES DATA
# ==================================================

df = data_loader.get_firewall_data()

if df.empty:
    st.warning("No firewall data available")
    st.stop()

# ==================================================
# LIVE IPTABLES VIEW
# ==================================================

st.subheader("IPTables rules")

st.dataframe(df, use_container_width=True, height=250)

# ==================================================
# SIMULATED SECURITY LOGS
# ==================================================

def generate_logs(df):
    logs = []
    base_time = datetime.now()

    for i, row in df.iterrows():
        port = str(row["port"])
        action = row["target"]

        if action == "DROP":
            level = "HIGH"
            msg = f"Connection blocked on port {port}"
        else:
            level = "LOW"
            msg = f"Allowed traffic on port {port}"

        logs.append({
            "timestamp": base_time - timedelta(minutes=i*3),
            "port": port,
            "action": action,
            "level": level,
            "message": msg
        })

    # Add anomaly simulation
    logs.append({
        "timestamp": base_time - timedelta(minutes=2),
        "port": "3389",
        "action": "ACCEPT",
        "level": "CRITICAL",
        "message": "RDP access attempt detected (suspicious)"
    })

    logs.append({
        "timestamp": base_time - timedelta(minutes=5),
        "port": "22",
        "action": "ACCEPT",
        "level": "MEDIUM",
        "message": "Multiple SSH connection attempts detected"
    })

    return pd.DataFrame(logs)

log_df = generate_logs(df)

# ==================================================
# LOG METRICS
# ==================================================

st.divider()

st.subheader("Log Summary")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Total Logs", len(log_df))

with c2:
    st.metric("Critical Events", len(log_df[log_df["level"] == "CRITICAL"]))

with c3:
    st.metric("Blocked Events", len(log_df[log_df["action"] == "DROP"]))

# ==================================================
# EVENT TIMELINE
# ==================================================

st.divider()

st.subheader("Event Timeline")

for _, row in log_df.sort_values("timestamp", ascending=False).iterrows():

    if row["level"] == "CRITICAL":
        color = "bad"
    elif row["level"] == "MEDIUM":
        color = "warn"
    else:
        color = "good"

    st.markdown(f"""
    <div class="section-box">
        <b>{row['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}</b><br>
        Port: {row['port']} | Action: {row['action']}<br>
        <span class="{color}">[{row['level']}]</span><br>
        {row['message']}
    </div>
    """, unsafe_allow_html=True)

# ==================================================
# RULE INSPECTION (IMPORTANT ADDITION)
# ==================================================

st.divider()

st.subheader("Firewall Rule Intelligence")

st.info("Analyzing iptables rules in real time...")

for _, row in df.iterrows():

    port = str(row["port"])
    action = row["target"]

    if action == "ACCEPT" and port in ["22", "3389", "23"]:
        st.warning(f"Risk Rule: Port {port} is exposed via ACCEPT policy")

    elif action == "DROP":
        st.success(f"Protective Rule: Port {port} is blocked")

# ==================================================
# SECURITY INSIGHT ENGINE
# ==================================================

st.divider()

st.subheader("AI Security Insight")

ports = df["port"].astype(str).tolist()

insights = []

if "3389" in ports:
    insights.append("RDP exposure detected in firewall rules")

if "22" in ports:
    insights.append("SSH access allowed — monitor brute force attempts")

if "23" in ports:
    insights.append("Telnet detected — legacy protocol risk")

if insights:
    for i in insights:
        st.error(i)
else:
    st.success("No major firewall misconfigurations detected")
