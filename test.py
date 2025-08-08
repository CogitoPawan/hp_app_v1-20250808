3. Unit tests
4. Dockerfile for containerization

│   └── tests/
│       ├── __init__.py

│       └── test_anomaly.py
├── Dockerfile

### 6. anomaly_detection_service/app/tests/test_anomaly.py

from fastapi.testclient import TestClient
from ..main import app
from ..services import detect_anomaly

client = TestClient(app)

def test_detect_anomaly():
    data = [10.5, 11.3, 12.1, 10.6, 10.8, 50.0]  # Example data with a clear anomaly
    response = client.post("/detect_anomaly", json={"data": data})
    assert response.status_code == 200
    assert response.json() == {"is_anomalous": True}

def test_detect_anomaly_no_outlier():
    data = [10.5, 11.3, 12.1, 10.6, 10.8]  # Example data with no clear anomaly
    response = client.post("/detect_anomaly", json={"data": data})
    assert response.status_code == 200
    assert response.json() == {"is_anomalous": False}

### 7. Dockerfile

FROM python:3.9-slim

WORKDIR /app

5. Run tests:

pytest app/tests

## Docker Instructions

1. Build the Docker image:

docker build -t anomaly-detection-service .

2. Run the Docker container:

docker run -p 8000:8000 anomaly-detection-service

## CI/CD

pytest==6.2.4

### 10. .gitignore

venv/
__pycache__/
*.pyc
.DS_Store
*.pyo
*.pyd
*.log
*.sqlite3

### 11. azure-pipelines.yml

trigger:
- main

jobs:

- job: Build_and_Test
  pool:

vmImage: 'ubuntu-latest'
  steps:
  - task: UsePythonVersion@0
    inputs:

versionSpec: '3.9'
    displayName: 'Use Python 3.9'

  - script: |
      python -m venv venv
      source venv/bin/activate

pytest app/tests

displayName: 'Run Unit Tests'

  - task: Docker@2
    inputs:
      containerRegistry: '<your_container_registry>'
      repository: 'anomaly-detection-service'
      command: 'buildAndPush'
      Dockerfile: 'Dockerfile'
      tags: |
        $(Build.BuildId)
    displayName: 'Build and Push Docker Image'

### Summary:

This code defines a microservice for anomaly detection using FastAPI, would likely fit your architectural recommendation. It incorporates a Dockerfile for easy containerization, a basic Azure CI/CD pipeline, and includes detailed setup instructions and unit tests. This serves as a foundation upon which additional services and features can be built and integrated.