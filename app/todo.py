# todo.py - simple todo endpoints
import os, json, time
from fastapi import APIRouter

router = APIRouter()
BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
TODO_FILE = os.path.join(BASE_DIR, "todo.json")

def load_todo():
    try:
        with open(TODO_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_todo(data):
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

@router.get("/todo/list")
def list_todo():
    return load_todo()

@router.post("/todo/add")
def add_todo(item: dict):
    todos = load_todo()
    new = {
        "id": int(time.time()*1000),
        "text": item.get("text", ""),
        "done": False
    }
    todos.append(new)
    save_todo(todos)
    return {"status":"ok", "todo": new}

@router.post("/todo/toggle")
def toggle_todo(payload: dict):
    todos = load_todo()
    tid = payload.get("id")
    for t in todos:
        if t["id"] == tid:
            t["done"] = not t.get("done", False)
            save_todo(todos)
            return {"status":"ok", "todo": t}
    return {"status":"not found"}
    
@router.post("/todo/delete")
def delete_todo(payload: dict):
    todos = load_todo()
    tid = payload.get("id")
    todos = [t for t in todos if t["id"] != tid]
    save_todo(todos)
    return {"status":"ok"}
