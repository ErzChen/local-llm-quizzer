from ollama import chat
import json
from pathlib import Path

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
    prompt = f"""Here are my study notes:
    {notes}
    Ask me one question that can be answered from these notes.
    Write only the question, not the answer."""

    messages = [{
        "role": "user",
        "content": prompt
    }]
    response = chat(
        model="qwen3:4b",
        messages=messages
    )

    question = response.message.content

print(question)
answer = input("Your answer: ")
grade_prompt = f"""Here are my study notes:
{notes}
What you asked:
{question}
My answer:
{answer}
Reply in exactly two lines.
Line 1: CORRECT or INCORRECT
Line 2: one sentence explaining why."""

check_response = chat(
    model="qwen3:4b",
    messages=[{
        "role": "user",
        "content": grade_prompt
    }]
)
check_response_message = check_response.message.content
print(check_response_message)
first_line = check_response_message.strip().split("\n")[0]
is_correct = first_line.strip("*. ").upper() == "CORRECT"

if not is_correct and not is_missed:
    missed.append(question)

if is_correct and is_missed:
    missed.remove(question)

missed_path.write_text(json.dumps(missed), encoding="utf-8")
