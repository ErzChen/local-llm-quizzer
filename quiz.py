from pathlib import Path
import json
import grader
import generator
import tools

missed = []
question = ""
is_missed = False
missed_path = Path("missed.json")

if missed_path.exists():
    missed = json.loads(missed_path.read_text(encoding="utf-8"))

asked = []
asked_path = Path("asked.json")

if asked_path.exists():
    asked = json.loads(asked_path.read_text(encoding="utf-8"))

if missed:
    question = missed[0]
    is_missed = True
else:
    question = generator.create_question(asked)
    asked.append(question)
    if len(asked) > 20:
        asked.pop(0)
    asked_path.write_text(json.dumps(asked), encoding="utf-8")

print(question)
answer = input("Your answer: ")
is_correct = grader.grade(question, answer)
tools.save_score(is_correct)

if not is_correct and not is_missed:
    missed.append(question)

if is_correct and is_missed:
    missed.remove(question)

missed_path.write_text(json.dumps(missed), encoding="utf-8")
