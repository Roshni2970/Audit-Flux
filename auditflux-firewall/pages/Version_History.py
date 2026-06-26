id="git_hist_01"
import streamlit as st
from datetime import datetime, timedelta
import data_loader

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Version History",
    layout="wide"
)

# ==================================================
# CSS (GIT + SOC STYLE)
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

.commit{
    background:#0f172a;
    border:1px solid #334155;
    padding:18px;
    border-radius:12px;
    margin-bottom:12px;
    font-family:monospace;
}

.hash{
    color:#cbd5e1;
    font-size:14px;
}

.tag{
    display:inline-block;
    padding:3px 10px;
    border-radius:8px;
    font-size:12px;
    font-weight:700;
}

.add{background:#00ff88;color:#000;}
.modify{background:#facc15;color:#000;}
.delete{background:#ff4d4d;color:#fff;}

</style>
""", unsafe_allow_html=True)

# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="main-header">

<div class="main-title">
VERSION HISTORY
</div>

<div class="sub-title">
Firewall Rule Change Tracking (Git-Style Audit Trail)
</div>

</div>
""", unsafe_allow_html=True)

# ==================================================
# LOAD LIVE DATA
# ==================================================

df = data_loader.get_firewall_data()

if df.empty:
    st.warning("No firewall data available")
    st.stop()

# ==================================================
# SIMULATED GIT HISTORY
# ==================================================

def generate_commits(df):
    commits = []
    base_time = datetime.now()

    actions = ["ADD", "MODIFY", "DELETE"]

    for i, row in df.iterrows():

        port = str(row["port"])
        target = row["target"]

        if target == "ACCEPT":
            action = "ADD"
        else:
            action = "DELETE"

        commits.append({
            "time": base_time - timedelta(days=i),
            "hash": f"a1b2c{i}d9",
            "message": f"{action} rule for port {port} ({target})",
            "port": port,
            "action": action
        })

    # Add manual history entries
    commits.insert(0, {
        "time": base_time,
        "hash": "HEAD",
        "message": "Initial firewall baseline loaded",
        "port": "-",
        "action": "ADD"
    })

    return commits

commits = generate_commits(df)

# ==================================================
# METRICS
# ==================================================

st.subheader("Repository Summary")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Total Commits", len(commits))

with c2:
    st.metric("Active Rules", len(df[df["target"] == "ACCEPT"]))

with c3:
    st.metric("Blocked Rules", len(df[df["target"] == "DROP"]))

st.divider()

# ==================================================
# TIMELINE VIEW (GIT STYLE)
# ==================================================

st.subheader("Commit History")

for c in commits:

    if c["action"] == "ADD":
        tag_class = "add"
    elif c["action"] == "MODIFY":
        tag_class = "modify"
    else:
        tag_class = "delete"

    st.markdown(f"""
    <div class="commit">
        <div class="hash">Commit: {c['hash']}</div>
        <b>{c['message']}</b><br><br>
        Port: {c['port']}<br>
        <span class="tag {tag_class}">{c['action']}</span><br><br>
        <small>{c['time'].strftime('%Y-%m-%d %H:%M:%S')}</small>
    </div>
    """, unsafe_allow_html=True)

# ==================================================
# INSIGHTS
# ==================================================

st.divider()

st.subheader("Audit Insights")

st.info(
"""
Firewall configuration has undergone rule changes based on port exposure analysis.

Most modifications relate to:
- Allowing essential services (SSH, HTTP)
- Blocking insecure legacy protocols (Telnet)
- Restricting high-risk remote access (RDP)
"""
)

# ==================================================
# SECURITY NOTE
# ==================================================

st.subheader("Security Summary")

ports = df["port"].astype(str).tolist()

if "3389" in ports:
    st.error("RDP is present in firewall rules history — high risk exposure detected")

if "22" in ports:
    st.warning("SSH rules have been modified or added — monitor authentication logs")

if "23" in ports:
    st.error("Telnet detected in history — deprecated insecure protocol")
