# Security Log Analysis & Suspicious Activity Detection System

## Project Overview

This is a Python-based cybersecurity project developed for defensive security monitoring. The system analyzes security logs and detects suspicious activities using predefined detection rules.

It detects repeated failed logins, unusual login times, multiple source IP addresses, access denied spikes, and successful login after repeated failures.

The system generates alerts, assigns severity levels, stores incident information in SQLite, and provides a Streamlit dashboard for monitoring.

## Features

- Security log parsing
- Log normalization
- Repeated failed login detection
- Unusual login time detection
- Multiple source IP detection
- Access denied detection
- Success after repeated failures detection
- Alert severity classification
- Incident management
- Analyst notes
- SQLite database
- Streamlit dashboard
- Alert filtering

## Technologies Used

- Python 3
- Pandas
- SQLite
- Streamlit
- Matplotlib
- CSV
- Linux / Kali Linux
- Git
- GitHub

## Project Structure

```text
Security_Log_analysis/
├── app.py
├── database.py
├── detection.py
├── incident_management.py
├── log_parser.py
├── normalize.py
├── requirements.txt
├── README.md
└── logs/
    └── security_logs.csv
