# 🔄 IoT Pipeline — Data Aggregation & Analysis

> End-to-end system: sensor data collection → SQLite storage → Hadoop processing → Flask REST API

## 📋 Overview

A complete **IoT data pipeline** that collects sensor data, stores it in SQLite, processes it with Hadoop MapReduce, and exposes results through a Flask REST API. Fully containerized with Docker.

## 🏗️ Architecture

```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│ Sensors  │───▶│  SQLite  │───▶│  Hadoop  │───▶│  Flask   │
│ (Data    │    │ Storage  │    │  Batch   │    │  REST    │
│  Ingest) │    │          │    │ Process  │    │  API     │
└──────────┘    └──────────┘    └──────────┘    └──────────┘
                      └───────────── Docker ──────────────┘
```

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/yacine924/iot-pipeline.git
cd iot-pipeline

# Run with Docker
docker-compose up --build

# API available at http://localhost:5000
```

### Without Docker

```bash
pip install -r requirements.txt
python app.py
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/data` | Retrieve all processed sensor data |
| `GET` | `/api/data/<id>` | Retrieve specific sensor reading |
| `GET` | `/api/stats` | Get aggregated statistics |
| `POST` | `/api/ingest` | Submit new sensor data |

## 📂 Project Structure

```
iot-pipeline/
├── app.py               # Flask REST API
├── data_ingestion/       # Sensor data collection
├── database/             # SQLite schema & operations
├── hadoop/               # MapReduce jobs
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## 🛠️ Technologies

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Hadoop](https://img.shields.io/badge/Hadoop-66CCFF?style=flat-square&logo=apache-hadoop&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

## 📄 License

MIT License
