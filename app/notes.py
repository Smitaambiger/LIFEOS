# notes.py - simple notes endpoints
import os, json, time
from fastapi import APIRouter

router = APIRouter()
BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
NOTES_FILE = os.path.join(BASE_DIR, "notes.json")

def load_notes():
    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_notes(data):
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

@router.get("/notes/list")
def list_notes():
    return load_notes()

@router.post("/notes/add")
def add_note(payload: dict):
    notes = load_notes()
    new = {
        "id": int(time.time()*1000),
        "title": payload.get("title", "Untitled"),
        "body": payload.get("body", "")
    }
    notes.append(new)
    save_notes(notes)
    return {"status":"ok","note": new}

@router.post("/notes/update")
def update_note(payload: dict):
    notes = load_notes()
    nid = payload.get("id")
    for n in notes:
        if n["id"] == nid:
            n["title"] = payload.get("title", n["title"])
            n["body"] = payload.get("body", n["body"])
            save_notes(notes)
            return {"status":"ok", "note": n}
    return {"status":"not found"}

@router.post("/notes/delete")
def delete_note(payload: dict):
    notes = load_notes()
    nid = payload.get("id")
    notes = [n for n in notes if n["id"] != nid]
    save_notes(notes)
    return {"status":"ok"}
