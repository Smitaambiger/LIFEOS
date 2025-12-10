# health.py - health endpoints
import os, json
from fastapi import APIRouter

router = APIRouter()
BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
if not os.path.exists(BASE_DIR):
    os.makedirs(BASE_DIR)
HEALTH_FILE = os.path.join(BASE_DIR, "health.json")

def load_health():
    try:
        with open(HEALTH_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"steps": [], "water": [], "sleep": [], "mood": []}

def save_health(data):
    with open(HEALTH_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

@router.get("/health/data")
def get_health():
    return load_health()

@router.post("/health/add")
def add_health(entry: dict):
    data = load_health()
    data["steps"].append(entry.get("steps", 0))
    data["water"].append(entry.get("water", 0))
    data["sleep"].append(entry.get("sleep", 0))
    data["mood"].append(entry.get("mood", "Neutral"))
    save_health(data)
    return {"status": "saved", "entry": entry}
