# assistant.py - simple assistant logic with optional external API.
import os
import json
from dotenv import load_dotenv

# load .env
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or os.getenv("GROQ_API_KEY")

# memory file
BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
if not os.path.exists(BASE_DIR):
    os.makedirs(BASE_DIR)
MEM_FILE = os.path.join(BASE_DIR, "memories.json")

def read_memories():
    try:
        with open(MEM_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def write_memory(text):
    mems = read_memories()
    mems.append(text)
    mems = mems[-200:]
    with open(MEM_FILE, "w", encoding="utf-8") as f:
        json.dump(mems, f, indent=2, ensure_ascii=False)

def fallback_reply(message):
    # very simple rule-based fallback so chat always works offline
    m = message.lower()
    if "hi" in m or "hello" in m:
        return "Welcome back! How can I help you today?"
    if "sleep" in m or "tired" in m:
        return "Try a short nap, drink water, and avoid heavy screens. Want me to add sleep to your health log?"
    if "todo" in m or "task" in m:
        return "You can add tasks in the To-Do tab. Tell me what task to add."
    return "Sorry, I don't know that. Try asking me about your health, tasks, or notes."

def chat_response(user_id, message):
    # Save message to memory
    write_memory(message)

    # If no external API key, return fallback
    if not OPENAI_API_KEY:
        return fallback_reply(message)

    # If user provided an API key, try to call OpenAI in a safe, minimal way.
    # NOTE: We include minimal code, but to keep this package simple we do not call libraries here by default.
    # If you want to integrate OpenAI, add openai package and implement API call here.
    return fallback_reply(message)
