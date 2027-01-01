from ollama import chat
import json
from pathlib import Path
import grader
import generator

notes_path = Path("notes.txt")
notes = notes_path.read_text(encoding="utf-8")

missed = []
question = ""
is_missed = False
missed_path = Path("missed.json")

if missed_path.exists():
    missed = json.loads(missed_path.read_text(encoding="utf-8"))

if missed:
    question = missed[0]
    is_missed = True
else:
    question = generator.create_question(notes)

print(question)
answer = input("Your answer: ")
is_correct = grader.grade(question, answer)

if not is_correct and not is_missed:
    missed.append(question)

if is_correct and is_missed:
    missed.remove(question)

missed_path.write_text(json.dumps(missed), encoding="utf-8")
