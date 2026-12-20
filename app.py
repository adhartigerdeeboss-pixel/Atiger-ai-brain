from fastapi import FastAPI
from pydantic import BaseModel
import os, requests
app = FastAPI(title="Tiger AI Brain")
class Q(BaseModel):
    question: str
KEY = os.environ.get("GEMINI_API_KEY", "")
def tiger(q: str):
    low = q.lower()
    if "who are you" in low:
        return "I am Tiger AI! Built by Boss Adhar Tiger in Juba, South Sudan!"
    if "face tv" in low:
        return "Face TV is Boss's app! Watch videos, share, connect!"
    if "hello" in low or "hi" in low:
        return "Hello Boss! Tiger is awake! Ask me anything!"
    if KEY:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={KEY}"
            data = {"contents": [{"parts": [{"text": f"You are Tiger AI, helpful assistant from South Sudan. Answer simply. Question: {q}"}]}]}
            r = requests.post(url, json=data, timeout=30)
            return r.json()["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            return f"Tiger had problem, try again Boss! {e}"
    return "Tiger ready! Add GEMINI_API_KEY in Render to unlock smart answers!"
@app.post("/ask")
def ask(d: Q):
    return {"answer": tiger(d.question)}
@app.get("/")
def home():
    return {"message": "Tiger AI Brain is ALIVE!", "smart": bool(KEY)}
