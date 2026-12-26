# 🚦 FlowMind AI
### Predict. Diagnose. Optimise. Explain.

**An Explainable, Predictive and Network-Aware Traffic Intelligence System**

## 📌 Overview

FlowMind AI is an intelligent traffic management prototype designed to analyse traffic conditions, identify possible congestion causes, recommend alternative routes and simulate traffic interventions.

The system combines machine learning, graph-based route optimisation and Explainable AI to support more informed traffic management decisions.

**Note:** This prototype currently uses simulated traffic data and illustrative intervention scenarios. It does not process live CCTV feeds or real-time traffic measurements.

## 🎯 Key Features

- **Traffic Congestion Prediction:** Classifies road congestion using a Random Forest model.
- **Root Cause Diagnosis:** Identifies possible contributors such as high vehicle volume, low speed, long queues and rainy weather.
- **Graph-Based Route Optimisation:** Uses NetworkX and traffic-speed-based edge weights to identify a recommended route through the road network.
- **Explainable AI:** Uses SHAP to explain model feature contributions.
- **Traffic Intervention Simulator:** Compares original queue conditions with illustrative signal optimisation and route diversion scenarios.
- **Interactive Traffic Map:** Displays road-level congestion predictions on a Chennai map.
- **Visual Analytics Dashboard:** Presents predictions, diagnosis, explanations and intervention comparisons.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn |
| Explainable AI | SHAP |
| Graph Algorithms | NetworkX |
| Data Processing | Pandas, NumPy |
| Visualisation | Chart.js, Leaflet |
| Map Data | OpenStreetMap |

## 🏗️ Project Structure

```text
FlowMind-AI/
│
├── backend/
│   ├── data/
│   │   └── traffic_data.csv
│   │
│   ├── services/
│   │   ├── traffic_service.py
│   │   ├── prediction_service.py
│   │   ├── diagnosis_service.py
│   │   ├── optimization_service.py
│   │   ├── explanation_service.py
│   │   └── simulation_service.py
│   │
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/hemalakshmi2008hema-ctrl/FlowMind-AI.git
cd FlowMind-AI
```

### 2. Navigate to the backend

```bash
cd backend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the backend server

```bash
uvicorn main:app --reload
```

Backend URL: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 7. Run the frontend

Return to the main project folder:

```bash
cd ..

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["Traffic Dataset (CSV)"] --> B["FastAPI Backend"]

    B --> C["Traffic Data Service"]

    C --> D["ML Prediction Service"]
    C --> E["Root Cause Diagnosis"]
    C --> F["Route Optimization"]
    C --> G["SHAP Explainability"]
    C --> H["Intervention Simulator"]

    D --> I["API Responses"]
    E --> I
    F --> I
    G --> I
    H --> I

    I --> J["Frontend Dashboard"]

    J --> K["Traffic Prediction Cards"]
    J --> L["Diagnosis Cards"]
    J --> M["Recommended Route"]
    J --> N["Explainable AI"]
    J --> O["Simulation Comparison"]

    J --> P["Leaflet Interactive Map"]
    J --> Q["Chart.js Visualizations"]

    P --> R["OpenStreetMap"]
```

## 🔄 System Workflow

1. Collect simulated traffic data.
2. Analyse vehicle count, average speed, road capacity and queue length.
3. Classify congestion using the ML model.
4. Diagnose possible congestion contributors.
5. Calculate a recommended route using graph-based optimisation.
6. Explain model predictions using SHAP.
7. Compare illustrative traffic intervention scenarios.
8. Display insights through an interactive dashboard.

## 🔮 Future Enhancements

- Integration with live CCTV feeds and vehicle detection.
- Time-series traffic forecasting.
- More realistic network-wide traffic simulation.
- Capacity-aware route diversion and signal optimisation.
- Integration with real-time traffic and weather APIs.
- Deployment for city-scale traffic monitoring.

## 👥 Team

**Team Name:** DynamicDuo

**Team ID:** NH26-T12

**Institution:** College of Engineering Guindy, Anna University

## 📄 Disclaimer

FlowMind AI is a hackathon prototype. Its current traffic dataset, predictions and intervention outcomes are intended for demonstration and experimentation. They should not be interpreted as validated real-world traffic measurements or operational traffic-control recommendations.