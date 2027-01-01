from ollama import chat

def create_question(notes: str) -> str: 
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

    return response.message.content