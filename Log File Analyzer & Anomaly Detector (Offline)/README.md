# 📊 Log File Analyzer & Anomaly Detector (Offline) 

## 💡 Overview
The **Log File Analyzer & Anomaly Detector** is a Python-based offline tool designed to analyze server or application log files and extract meaningful insights.

It parses log entries, summarizes log levels, identifies peak activity periods, and detects **anomalies such as sudden error spikes** — all without using external APIs or internet access.

This project reflects real-world practices used in **DevOps, system monitoring, and cybersecurity**.

---

## 🚀 Features

### 📄 Log Parsing
- Reads large `.log` files efficiently
- Extracts:
  - Timestamp  
  - Log level (INFO, WARNING, ERROR, CRITICAL)
  - Message text

### 📊 Log Level Summary
- Counts occurrences of each log level
- Helps identify system health at a glance

### ⏱ Activity Analysis
- Groups log events by hour
- Highlights peak activity periods

### 🚨 Anomaly Detection
- Detects unusually high log activity using statistical thresholds
- Flags potential error spikes automatically

### 🔥 Error Analysis
- Lists the most common ERROR and CRITICAL messages
- Helps identify recurring failures

### 🌐 Fully Offline
- No internet connection required
- No external dependencies

---

## 🧠 Concepts & Technologies Used
- Python
- Regular expressions (`re`)
- File handling
- Time-based data aggregation
- Basic statistical anomaly detection
- Counters and dictionaries
- CLI-based reporting

---

## 📦 Installation

No external libraries required.

### Run the program:
```bash
python log_analyzer.py
