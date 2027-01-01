from pathlib import Path
from ollama import chat

def grade(question: str, answer: str) -> bool:
    if not answer.strip():
        return False
    notes_path = Path("notes.txt")
    notes = notes_path.read_text(encoding="utf-8")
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
    return first_line.strip("*. ").upper() == "CORRECT"