│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── services.py
│   ├── anomaly.py

### 1. anomaly_detection_service/app/main.py

from fastapi import FastAPI, HTTPException
from .schemas import AnomalyRequest, AnomalyResponse
from .services import detect_anomaly
import logging

app = FastAPI()