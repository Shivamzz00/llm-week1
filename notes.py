import json
import sys
from pathlib import Path

FILE = Path("notes.json")

def load_notes():
    if FILE.exists():
        return json.loads(FILE.read_text())
    return []

def save_notes(notes):
    FILE.write_text(json.dumps(notes, indent=2))

def add(text):
    notes = load_notes()
    notes.append({"id": len(notes) + 1, "text": text})
    save_notes(notes)
    print(f"Added note {len(notes)}")

def list_notes():
    for n in load_notes():
        print(f"{n['id']}. {n['text']}")

if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else "list"
    if command == "add":
        add(" ".join(sys.argv[2:]))
    else:
        list_notes()