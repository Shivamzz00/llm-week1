import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from google.genai import types

db = sqlite3.connect(":memory:", check_same_thread=False)
db.execute("CREATE TABLE sales (region TEXT, quarter TEXT, revenue INTEGER)")
db.executemany("INSERT INTO sales VALUES (?, ?, ?)", [
    ("North", "Q2", 120), ("North", "Q3", 150),
    ("South", "Q2", 200), ("South", "Q3", 180),
])

def get_sales(region: str, quarter: str) -> dict:
    """Return revenue in thousands for a region (North or South) and quarter (Q2 or Q3)."""
    row = db.execute(
        "SELECT revenue FROM sales WHERE region=? AND quarter=?", (region, quarter)
    ).fetchone()
    return {"revenue": row[0]} if row else {"error": "no data"}

def get_total_revenue(quarter: str) -> dict:
    """Return sum of revenue in thousands for a quarter (Q2 or Q3)."""
    row = db.execute(
        "SELECT SUM(revenue) FROM sales WHERE quarter=?", (quarter)
    ).fetchone()
    return {"revenue": row[0]} if row else {"error": "no data"}

client = genai.Client()
config = types.GenerateContentConfig(
    system_instruction=(
        "You are a BI assistant for sales managers. Use the get_sales tool for any number. "
        "Never invent figures. If data is missing, say so. Keep answers under 60 words."
    ),
    tools=[get_sales,get_total_revenue],
    temperature=0,
)

app = FastAPI()
sessions = {}  # session_id -> chat object holding that user's history

class ChatIn(BaseModel):
    session_id: str
    message: str

@app.post("/chat")
def chat(body: ChatIn):
    if body.session_id not in sessions:
        sessions[body.session_id] = client.chats.create(model="gemini-3.5-flash-lite", config=config)
    reply = sessions[body.session_id].send_message(body.message)
    return {"answer": reply.text}