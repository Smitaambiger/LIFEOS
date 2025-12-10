# main.py - LifeOS FastAPI backend (single-file router include)

import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# import routers
from app.assistant import chat_response
from app.health import router as health_router
from app.todo import router as todo_router
from app.notes import router as notes_router
from app.habits import router as habits_router

app = FastAPI(title="LifeOS")

# static folder
static_path = os.path.join(os.path.dirname(__file__), "static")
if not os.path.exists(static_path):
    os.makedirs(static_path)
app.mount("/static", StaticFiles(directory=static_path), name="static")

# index page
@app.get("/", response_class=HTMLResponse)
async def index():
    index_file = os.path.join(static_path, "index.html")
    with open(index_file, "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())

# chat model request
class ChatRequest(BaseModel):
    user_id: str
    message: str

@app.post("/chat")
async def chat_api(req: ChatRequest):
    reply = chat_response(req.user_id, req.message)
    return {"reply": reply}

# include routers
app.include_router(health_router)
app.include_router(todo_router)
app.include_router(notes_router)
app.include_router(habits_router)
