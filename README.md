# 🔐 AuditFlux – Linux Firewall Audit System with AI Dashboard

##  Overview

AuditFlux is a cybersecurity project that performs **real-time firewall auditing on Ubuntu using Linux iptables** and visualizes the collected data through an interactive **Streamlit dashboard**. The system parses firewall rules, analyzes security risks, and provides AI-based recommendations to help administrators understand and improve their firewall configurations.

---

## Features

* Real firewall auditing using **Linux iptables**
* Interactive **Streamlit dashboard**
*  Blocked ports analysis
*  Allowed services analysis
*  AI-powered firewall audit assistant
*  Git-like version history of firewall configurations
*  Charts and visualizations for firewall insights
*  Security recommendations and risk analysis

---

##  System Architecture

```text
Linux Firewall (iptables)
           ↓
    Data Collection
       (iptables -S)
           ↓
     Python Parser
           ↓
    Structured DataFrame
           ↓
   Streamlit Dashboard
           ↓
 ┌───────────────────────────┐
 │ Firewall Overview         │
 │ Block Analysis            │
 │ Allow Analysis            │
 │ Log Analysis              │
 │ AI Audit Assistant        │
 │ Version History           │
 └───────────────────────────┘
```

---

## 📂 Project Structure

```text
AuditFlux/
│
├── app.py
├── data_loader.py
├── firewall_rules.txt
├── requirements.txt
├── README.md
│
├── pages/
│   ├── AI_Audit_Assistant.py
│   ├── Allow_Analysis.py
│   ├── Block_Analysis.py
│   ├── Log_Analysis.py
│   └── Version_History.py
│
├── SAMPLE_RULES.ipt
├── setup.sh
└── test_installation.py
```

---

## ⚙️ Technologies Used

* Python 3
* Linux Ubuntu
* iptables
* Streamlit
* Pandas
* Plotly
* Regex Parsing

---


## Configure Sample Firewall Rules

```bash
sudo iptables -A INPUT -p tcp --dport 22 -j DROP
sudo iptables -A INPUT -p tcp --dport 3389 -j DROP
sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT
```

---


##  Dashboard Modules

### Firewall Overview

Displays all firewall rules collected from Ubuntu.

### Block Analysis

Shows blocked ports and visualizes DROP rules.

### Allow Analysis

Displays allowed services and exposed ports.

### Log Analysis

Analyzes firewall activity and presents security insights.

### AI Audit Assistant

Provides:

* Risk scoring
* Rule explanations
* Security recommendations

### Version History

Tracks firewall configuration changes in a Git-like format.



## Example Firewall Rules

| Port | Action | Purpose            |
| ---- | ------ | ------------------ |
| 22   | DROP   | Block SSH access   |
| 3389 | DROP   | Block RDP access   |
| 80   | ACCEPT | Allow HTTP traffic |


## Learning Outcomes

* Configured and audited Linux firewalls using iptables.
* Parsed firewall data using Python.
* Built an interactive cybersecurity dashboard.
* Analyzed firewall risks and security posture.
* Implemented AI-based firewall recommendations.



