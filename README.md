# 🚗 IoT Vehicle Tracking & Theft Prevention System

## 📌 Overview

The IoT Vehicle Tracking & Theft Prevention System is a GPS-based vehicle monitoring solution designed to track vehicle movement, detect unauthorized activity, and generate alerts when a vehicle leaves a predefined safe zone.

This project demonstrates the use of IoT concepts such as GPS tracking, geofencing, cloud integration, data logging, analytics, and theft detection.

The project includes:

- Vehicle Tracking Simulation
- Geofence Monitoring
- Theft Detection
- Interactive Map Dashboard
- CSV Data Logging
- PDF Report Generation
- Analytics Visualization
- ESP32 Hardware Design

---

## 🎯 Problem Statement

Vehicle theft and unauthorized vehicle usage are common problems. Traditional security systems often fail to provide real-time tracking and instant alerts.

This project provides:

- Real-time vehicle location monitoring
- Geofence-based security
- Theft alert generation
- Route history logging
- Cloud-ready architecture

---

## ⚙️ Features

### Vehicle Tracking
- GPS coordinate monitoring
- Google Maps link generation
- Location history storage

### Geofence Monitoring
- Safe zone definition
- Automatic boundary checking
- Geofence alert generation

### Theft Detection
- Detects vehicle movement outside safe area
- Generates theft alerts
- Logs suspicious activity

### Reporting
- CSV report generation
- PDF report generation
- Analytics chart generation

### Dashboard
- Interactive map visualization
- Route tracking
- Alert monitoring

---

## 🏗️ System Architecture

```text
GPS Module
    │
    ▼
ESP32
    │
    ▼
WiFi / MQTT
    │
    ▼
Cloud Dashboard
    │
    ▼
Geofence Engine
    │
    ▼
Alert System
```

---

## 📂 Project Structure

```text
IoT-Vehicle-Tracking-Theft-Prevention-System/

├── arduino_code/
│   └── vehicle_tracker_esp32.ino

├── python_simulation/
│   ├── vehicle_simulator.py
│   ├── theft_detection.py
│   ├── map_dashboard.py
│   ├── generate_report.py
│   └── analytics.py

├── dashboard/
│   └── vehicle_map.html

├── data/
│   └── location_history.csv

├── outputs/
│   └── vehicle_analysis.png

├── reports/
│   └── Vehicle_Report.pdf

├── circuit_diagram/
│   └── diagram.png

├── images/
│   └── screenshots/

├── README.md
├── requirements.txt
└── main.py
```

---

## 🧰 Technologies Used

- Python
- ESP32
- GPS Tracking Concepts
- Pandas
- Matplotlib
- Folium
- ReportLab
- Arduino IDE
- Git
- GitHub

---

## ▶️ How To Run

### Activate Virtual Environment

```bash
source venv/bin/activate
```

### Run Vehicle Simulator

```bash
python python_simulation/vehicle_simulator.py
```

### Run Theft Detection

```bash
python python_simulation/theft_detection.py
```

### Generate Dashboard

```bash
python python_simulation/map_dashboard.py
```

### Generate PDF Report

```bash
python python_simulation/generate_report.py
```

### Generate Analytics

```bash
python python_simulation/analytics.py
```

---

## 📊 Outputs

### Generated Files

- location_history.csv
- Vehicle_Report.pdf
- vehicle_analysis.png
- vehicle_map.html

---

## 🚨 Theft Detection Logic

If the vehicle moves beyond the predefined geofence radius:

- Theft Alert Generated
- Alert Logged
- Dashboard Updated
- Report Updated

---

## 🔌 Hardware Components

| Component | Purpose |
|------------|------------|
| ESP32 | Main Controller |
| GPS Module | Location Tracking |
| Relay | Engine Lock Control |
| Buzzer | Alert Generation |
| WiFi | Cloud Communication |
| Power Supply | System Power |

---

## ☁️ Future Improvements

- Live MQTT Dashboard
- Blynk Integration
- ThingSpeak Integration
- Telegram Alerts
- SMS Notifications
- Mobile Application
- Real GPS Hardware Deployment

---

## 🎓 Learning Outcomes

Through this project I learned:

- IoT System Design
- GPS Tracking Concepts
- Geofencing Logic
- Theft Detection Systems
- Data Logging
- Dashboard Visualization
- Python Automation
- Git & GitHub Project Management

---

## 👨‍💻 Author
Arppitha R A
Student IoT Project

IoT Vehicle Tracking & Theft Prevention System

Built for learning, portfolio development, and placement preparation.