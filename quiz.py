from ollama import chat

with open("notes.txt", encoding="utf-8") as f: 
    notes = f.read()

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
Is my answer correct or incorrect, please state one with reasoning."""

check_response = chat(
    model="qwen3:4b",
    messages=[{
        "role": "user",
        "content": grade_prompt
    }]
)

print(check_response.message.content)