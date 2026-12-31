from ollama import chat
import json
from pathlib import Path

with open("notes.txt", encoding="utf-8") as file: 
    notes = file.read()

missed = []
question = ""
is_missed = False
if Path("missed.json").exists():
    with open("missed.json", encoding="utf-8") as file:
        missed = json.load(file)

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

with open("missed.json", "w", encoding="utf-8") as file:
    json.dump(missed, file)
