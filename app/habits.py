# habits.py - simple habit endpoints
import os, json, time
from fastapi import APIRouter

router = APIRouter()
BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
HABITS_FILE = os.path.join(BASE_DIR, "habits.json")

def load_habits():
    try:
        with open(HABITS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_habits(data):
    with open(HABITS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

@router.get("/habits/list")
def list_habits():
    return load_habits()

@router.post("/habits/add")
def add_habit(payload: dict):
    habits = load_habits()
    new = {
        "id": int(time.time()*1000),
        "name": payload.get("name", "habit"),
        "streak": 0,
        "done_today": False
    }
    habits.append(new)
    save_habits(habits)
    return {"status":"ok","habit": new}

@router.post("/habits/tick")
def tick_habit(payload: dict):
    habits = load_habits()
    hid = payload.get("id")
    for h in habits:
        if h["id"] == hid:
            if not h.get("done_today"):
                h["done_today"] = True
                h["streak"] = h.get("streak",0) + 1
            else:
                h["done_today"] = False
            save_habits(habits)
            return {"status":"ok","habit": h}
    return {"status":"not found"}
