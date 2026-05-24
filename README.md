# 🔋 Battery Health Prediction API

A FastAPI service that predicts battery capacity and health status (`Healthy`, `Needs Attention`, `Red Flag`) from IoT telemetry data.

---

## 🚀 Features
- Predicts **current capacity** from sensor features
- Returns **battery status flag** based on thresholds
- REST API with Swagger UI (`/docs`)
- Dockerized for easy deployment

---
For Uvicorn app
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8080
Open http://127.0.0.1:8080/docs to test.

For Docker app
Run from the root folder-
docker build -t battery-api .
docker run -p 8080:8080 battery-api
http://127.0.0.1:8080/docs

