\# Sales chatbot API



A FastAPI chatbot that answers sales questions by querying a database.

It keeps conversation history per user, so follow-up questions work.



\## How it works

\- FastAPI endpoint: POST /chat

\- Gemini model with a get\_sales tool that queries SQLite

\- A system prompt that stops the model inventing numbers



\## How to run

1\. pip install fastapi uvicorn google-genai pydantic

2\. Set GEMINI\_API\_KEY in PowerShell

3\. uvicorn chatbot:app --reload

4\. Open http://127.0.0.1:8000/docs



\## Example

Q: How much revenue did North make in Q3?

A: North made 150 thousand in Q3.



\## What I learned

Notes on tool calling, sessions and what happened when the data was missing.

