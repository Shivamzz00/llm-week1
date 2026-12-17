import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
FILE = Path("notes.json")


class NoteIn(BaseModel):
    text: str


def load_notes():
    if FILE.exists():
        return json.loads(FILE.read_text())
    return []


def save_notes(notes):
    FILE.write_text(json.dumps(notes, indent=2))


@app.get("/")
def home():
    return {"message": "Notes API is running"}


@app.get("/notes")
def list_notes():
    return load_notes()


@app.post("/notes")
def add_note(note: NoteIn):
    notes = load_notes()
    new_id = max([n["id"] for n in notes], default=0) + 1
    notes.append({"id": new_id, "text": note.text})
    save_notes(notes)
    return {"id": new_id, "text": note.text}


@app.get("/notes/search")
def search_notes(word: str):
    return [n for n in load_notes() if word.lower() in n["text"].lower()]


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    notes = load_notes()
    remaining = [n for n in notes if n["id"] != note_id]
    if len(remaining) == len(notes):
        raise HTTPException(status_code=404, detail="Note not found")
    save_notes(remaining)
    return {"deleted": note_id}