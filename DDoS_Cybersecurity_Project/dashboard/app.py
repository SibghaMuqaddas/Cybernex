
from flask import Flask, render_template_string, request
import csv
import os
from collections import Counter

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

NORMAL_FILE = os.path.join(PROJECT_DIR, "simulator", "normal_traffic.csv")
ABNORMAL_FILE = os.path.join(PROJECT_DIR, "simulator", "abnormal_traffic.csv")
DEFENSE_FILE = os.path.join(PROJECT_DIR, "reports", "defense_report.csv")


def read_csv(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            return list(csv.DictReader(file))
    except Exception:
        return []


normal = read_csv(NORMAL_FILE)
abnormal = read_csv(ABNORMAL_FILE)
defense = read_csv(DEFENSE_FILE)


def get_ip(row):
    return row.get("ip_address") or row.get("source_ip") or row.get("ip") or "Unknown"


def get_status(row):
    for key, value in row.items():
        if key.lower() in ("status", "action", "result", "decision"):
            return str(value).upper()
    return ""


def get_ip_counts():
    return Counter(get_ip(row) for row in abnormal)


@app.route("/")
def dashboard():
    page = request.args.get("page", "overview")

    pages = {
        "overview": "Security Overview",
        "traffic": "Traffic Analysis",
        "ips": "IP Monitoring",
        "alerts": "Threat Alerts",
        "reports": "Defense Reports"
    }

    if page not in pages:
        page = "overview"

    ip_counts = get_ip_counts()
    suspicious = [
        {"ip": ip, "requests": count}
        for ip, count in ip_counts.items()
        if count > 10
    ]

    allowed = sum(1 for row in defense if "ALLOW" in get_status(row))
    limited = sum(1 for row in defense if "LIMIT" in get_status(row))

    stats = {
        "normal": len(normal),
        "abnormal": len(abnormal),
        "ips": len(suspicious),
        "allowed": allowed,
        "limited": limited
    }

    if page == "traffic":
        headers = list(normal[0].keys()) if normal else []
        rows = normal + abnormal
        title = "Traffic Analysis"
        description = "Comparison of normal and abnormal simulated traffic."

    elif page == "ips":
        headers = ["IP Address", "Abnormal Requests"]
        rows = suspicious
        title = "IP Monitoring"
        description = "IP addresses with more than 10 simulated requests."

    elif page == "alerts":
        headers = ["Alert", "Details", "Status"]
        rows = [
            {
                "Alert": "High traffic activity",
                "Details": f"{len(abnormal)} abnormal simulated requests",
                "Status": "REVIEW"
            },
            {
                "Alert": "Suspicious IP activity",
                "Details": f"{len(suspicious)} IP addresses exceeded the threshold",
                "Status": "WARNING"
            }
        ]
        title = "Threat Alerts"
        description = "Alerts generated from the project's simulated traffic."

    elif page == "reports":
        headers = list(defense[0].keys()) if defense else []
        rows = defense
        title = "Defense Reports"
        description = "Offline rate-limiting simulation results."

    else:
        headers = []
        rows = []
        title = "Security Overview"
        description = "Summary of your cybersecurity simulation."

    return render_template_string(PAGE,
        page=page,
        pages=pages,
        stats=stats,
        title=title,
        description=description,
        headers=headers,
        rows=rows,
        normal=normal,
        abnormal=abnormal,
        defense=defense
    )


PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>CYBERNEX | Security Dashboard</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    background: #0b1120;
    color: #e5eaf3;
    font-family: Arial, sans-serif;
}
.sidebar {
    position: fixed;
    width: 245px;
    height: 100vh;
    background: #111c30;
    padding: 28px 16px;
}
.logo {
    font-size: 23px;
    font-weight: bold;
    color: #38bdf8;
    margin: 0 10px 38px;
}
.menu {
    display: block;
    padding: 15px 13px;
    margin: 8px 0;
    border-radius: 8px;
    color: #aab8ce;
    text-decoration: none;
    transition: 0.2s;
}
.menu:hover, .menu.active {
    background: #203450;
    color: #38bdf8;
}
.main {
    margin-left: 245px;
    padding: 32px;
}
.top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30px;
}
h1 { margin: 0; font-size: 27px; }
.subtitle { color: #91a1b8; margin-top: 9px; }
.online {
    color: #4ade80;
    font-size: 13px;
}
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
    gap: 16px;
    margin: 25px 0;
}
.card, .panel {
    background: #142238;
    border: 1px solid #263b56;
    border-radius: 12px;
    padding: 22px;
}
.card p { color: #9eafc5; margin: 0 0 14px; }
.number { font-size: 30px; font-weight: bold; color: #38bdf8; }
.panel { margin-top: 20px; }
.panel h2 { font-size: 18px; margin-top: 0; }
table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 15px;
    font-size: 14px;
}
th, td {
    padding: 13px;
    text-align: left;
    border-bottom: 1px solid #293c55;
}
th { color: #38bdf8; }
td { color: #d0d9e7; }
.empty { color: #9eafc5; padding: 18px 0; }
.bar {
    height: 10px;
    background: #263b56;
    border-radius: 10px;
    overflow: hidden;
    margin: 12px 0 20px;
}
.fill { height: 100%; background: #38bdf8; }
footer { color: #71839c; margin-top: 35px; font-size: 12px; }
@media(max-width:700px) {
    .sidebar { position: relative; width: 100%; height: auto; }
    .main { margin-left: 0; padding: 20px; }
    .top { align-items: flex-start; gap: 15px; flex-direction: column; }
}
</style>
</head>
<body>

<aside class="sidebar">
    <div class="logo">⬡ CYBERNEX</div>
    {% for key, name in pages.items() %}
    <a class="menu {% if page == key %}active{% endif %}"
       href="/?page={{ key }}">
       {% if key == "overview" %}▣
       {% elif key == "traffic" %}◈
       {% elif key == "ips" %}⌁
       {% elif key == "alerts" %}◉
       {% else %}⬡{% endif %}
       &nbsp; {{ name }}
    </a>
    {% endfor %}
</aside>

<main class="main">
    <div class="top">
        <div>
            <h1>{{ title }}</h1>
            <div class="subtitle">{{ description }}</div>
        </div>
        <div class="online">● SIMULATION DATA</div>
    </div>

    {% if page == "overview" %}
    <div class="cards">
        <div class="card"><p>Normal Requests</p><div class="number">{{ stats.normal }}</div></div>
        <div class="card"><p>Abnormal Requests</p><div class="number">{{ stats.abnormal }}</div></div>
        <div class="card"><p>Suspicious IPs</p><div class="number">{{ stats.ips }}</div></div>
        <div class="card"><p>Allowed Requests</p><div class="number">{{ stats.allowed }}</div></div>
        <div class="card"><p>Rate Limited</p><div class="number">{{ stats.limited }}</div></div>
    </div>

    <div class="panel">
        <h2>Traffic Summary</h2>
        <p>Normal traffic: {{ stats.normal }} requests</p>
        <div class="bar"><div class="fill" style="width:{{ (stats.normal / (stats.normal + stats.abnormal) * 100) if stats.normal + stats.abnormal else 0 }}%"></div></div>
        <p>Abnormal traffic: {{ stats.abnormal }} requests</p>
        <div class="bar"><div class="fill" style="width:{{ (stats.abnormal / (stats.normal + stats.abnormal) * 100) if stats.normal + stats.abnormal else 0 }}%"></div></div>
    </div>

    {% elif page == "traffic" %}
    <div class="cards">
        <div class="card"><p>Normal Requests</p><div class="number">{{ stats.normal }}</div></div>
        <div class="card"><p>Abnormal Requests</p><div class="number">{{ stats.abnormal }}</div></div>
    </div>
    <div class="panel">
        <h2>Traffic Records</h2>
        {% if rows %}
        <table><tr>{% for h in headers %}<th>{{ h }}</th>{% endfor %}</tr>
        {% for row in rows %}
        <tr>{% for h in headers %}<td>{{ row.get(h, "") }}</td>{% endfor %}</tr>
        {% endfor %}</table>
        {% else %}<p class="empty">No traffic CSV data found.</p>{% endif %}
    </div>

    {% elif page == "ips" %}
    <div class="panel">
        <h2>Suspicious IP Addresses</h2>
        {% if rows %}
        <table><tr><th>IP Address</th><th>Abnormal Requests</th></tr>
        {% for row in rows %}
        <tr><td>{{ row.ip }}</td><td>{{ row.requests }}</td></tr>
        {% endfor %}</table>
        {% else %}<p class="empty">No suspicious IP records found.</p>{% endif %}
    </div>

    {% elif page == "alerts" %}
    <div class="panel">
        <h2>Threat Alerts</h2>
        <table><tr><th>Alert</th><th>Details</th><th>Status</th></tr>
        {% for row in rows %}
        <tr><td>{{ row.Alert }}</td><td>{{ row.Details }}</td><td>{{ row.Status }}</td></tr>
        {% endfor %}</table>
        <p class="empty">These alerts are based on the offline simulated dataset.</p>
    </div>

    {% elif page == "reports" %}
    <div class="panel">
        <h2>Defense Report Records</h2>
        {% if rows %}
        <table><tr>{% for h in headers %}<th>{{ h }}</th>{% endfor %}</tr>
        {% for row in rows %}
        <tr>{% for h in headers %}<td>{{ row.get(h, "") }}</td>{% endfor %}</tr>
        {% endfor %}</table>
        {% else %}<p class="empty">No defense report found. Run defense.py first.</p>{% endif %}
    </div>
    {% endif %}

    <footer>CYBERNEX • Educational DDoS Simulation Project • Offline data only</footer>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
