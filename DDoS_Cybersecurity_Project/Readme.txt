# CYBERNEX
### Python-Based DDoS Detection and Prevention System

## 📌 Project Overview

CYBERNEX is a beginner-level cybersecurity project developed using Python. It demonstrates the basic concepts of Distributed Denial of Service (DDoS) detection and prevention through simulated network traffic.

The system generates normal and abnormal traffic, analyses traffic records, identifies suspicious activity, applies rate limiting, and presents the results through a Flask-based web dashboard.

## 🎯 Project Objectives

- Understand how DDoS attacks affect network services.
- Simulate normal and abnormal network traffic.
- Identify suspicious traffic patterns.
- Implement basic rate-limiting techniques.
- Visualize traffic analysis and prevention results.
- Generate reports for security analysis.

## ⚙️ Technologies Used

- Python
- Flask
- CSV (Comma-Separated Values)
- HTML
- CSS
- JavaScript

## 🚀 Main Features

1. **Normal Traffic Simulation:** Generates normal network request records.
2. **Abnormal Traffic Simulation:** Generates simulated suspicious traffic.
3. **Traffic Detection:** Analyses traffic records to identify suspicious activity.
4. **Rate Limiting:** Demonstrates basic traffic control.
5. **Security Dashboard:** Displays traffic statistics and prevention results.
6. **CSV Reporting:** Stores traffic and defense results for further analysis.

## 📊 Sample Project Results

| Metric | Result |
|---|---:|
| Normal Requests | 20 |
| Abnormal Requests | 200 |
| Suspicious IPs | 10 |
| Allowed Requests | 100 |
| Rate-Limited Requests | 100 |

## 📂 Project Structure

```text
CYBERNEX/
│
├── simulator/
│   ├── normal_traffic.py
│   └── abnormal_traffic.py
│
├── detection/
│   └── ddos_detector.py
│
├── prevention/
│   └── defense.py
│
├── reports/
│   └── defense_report.csv
│
├── dashboard/
│   └── app.py
│
└── README.md
```

*Note: Folder structure may vary according to the actual repository.*

## ▶️ How to Run

1. Install Python.
2. Install the required dependencies.
3. Generate the simulated traffic datasets.
4. Run the detection and prevention components.
5. Start the Flask dashboard:

```bash
python app.py
```

6. Open the local address displayed in the terminal in your browser.

## 🎓 Learning Outcomes

Through this project, I learned about:

- Network traffic fundamentals.
- DDoS attack concepts.
- Python-based traffic simulation.
- CSV data handling.
- Basic threat detection.
- Rate-limiting techniques.
- Flask dashboard development.

## ⚠️ Disclaimer

CYBERNEX is an educational cybersecurity simulation project. It uses simulated traffic data for learning and demonstration purposes. It is not a production-grade DDoS protection system.

## 👩‍💻 Author

**Sibgha Muqaddas**

Cybersecurity Fundamentals  
BANO QABIL, Lahore

---

*Developed for educational and cybersecurity learning purposes.*