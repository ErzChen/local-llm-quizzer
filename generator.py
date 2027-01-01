from ollama import chat
from pathlib import Path
import json

def create_question(prev=[]) -> str: 
    notes_path = Path("notes.txt")
    notes = notes_path.read_text(encoding="utf-8")
    prompt = ""
    if not prev:
        prompt = f"""Here are my study notes:
        {notes}
        Ask me one question that can be answered from these notes.
        Write only the question, not the answer."""
    else:
        prompt = f"""Here are my study notes:
        {notes}

        Here are previous questions:
        {prev}
        
        Ask me one question that can be answered from these notes while not being a previous question.
        Write only the question, not the answer."""

    messages = [{
        "role": "user",
        "content": prompt
    }]
    response = chat(
        model="qwen3:4b",
        messages=messages
    )

    return response.message.content

def create_batch(amount=20):
    generated = []
    for _ in range(amount):
        generated.append(create_question(generated))

    Path("questions.json").write_text(json.dumps(generated), encoding="utf-8")

if __name__ == "__main__":
    create_batch(20)