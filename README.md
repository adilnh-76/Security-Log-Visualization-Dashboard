# Security Log Visualization Dashboard

A Python-based cybersecurity log analysis project that processes login activity data and visualizes suspicious authentication patterns using Pandas and Matplotlib.

---

## Project Overview

This project analyzes system login logs to identify:

- Failed login attempts
- Most active users
- Hourly login trends
- Late-night login activity
- Suspicious authentication behavior

The project demonstrates basic security analytics and log monitoring using Python data analysis libraries.

---

## Features

- Login status analysis
- Failed login detection
- User activity monitoring
- Hourly login trend analysis
- Late-night login identification
- Automated chart generation
- Security log visualization

---

## Technologies Used

- Python
- Pandas
- Matplotlib

---

## Project Structure

```text
Security-Log-Visualization-Dashboard/
│
├── charts/
│   ├── failed_login_attempts.png
│   ├── login_activity_by_hour.png
│   ├── login_status_count.png
│   └── top_active_users.png
│
├── login_logs.csv
├── main.py
├── README.md
└── requirements.txt
```

---

## Visualizations

The project automatically generates:

- Login Status Count Chart
- Top Active Users Chart
- Failed Login Attempts Chart
- Login Activity by Hour Chart

All charts are saved inside the `charts/` folder.

---

## Analysis Performed

### Login Status Analysis

Analyzes successful and failed authentication attempts.

### User Activity Monitoring

Identifies the most active users in the system.

### Failed Login Detection

Detects users with repeated failed login attempts.

### Hourly Login Trends

Analyzes login activity distribution by hour.

### Late-Night Login Monitoring

Identifies suspicious late-night authentication activity.

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/adilnh-76/Security-Log-Visualization-Dashboard.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Project

```bash
python main.py
```

---

## Future Improvements

- PostgreSQL integration
- Streamlit dashboard
- Real-time monitoring
- Brute force attack detection
- IP address analysis
- Machine learning anomaly detection

---

## Author

Adil
