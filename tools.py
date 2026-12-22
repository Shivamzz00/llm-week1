import sqlite3
from google import genai
from google.genai import types

# a small in-memory database with sample data
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE sales (region TEXT, quarter TEXT, revenue INTEGER)")
db.executemany("INSERT INTO sales VALUES (?, ?, ?)", [
    ("North", "Q2", 120), ("North", "Q3", 150),
    ("South", "Q2", 200), ("South", "Q3", 180),
])

def get_sales(region: str, quarter: str) -> dict:
    """Return revenue in thousands for a region ('North' or 'South') and quarter ('Q2' or 'Q3')."""
    row = db.execute(
        "SELECT revenue FROM sales WHERE region=? AND quarter=?", (region, quarter)
    ).fetchone()
    return {"revenue": row[0]} if row else {"error": "no data"}

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="How much did East grow from Q2 to Q3, in percent?",
    config=types.GenerateContentConfig(tools=[get_sales], temperature=0),
)
print(response.text)