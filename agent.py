import tools
from ollama import chat

response = chat(
    model="qwen3:4b",
    messages=[{
        "role": "user",
        "content": "I got that question right, record it",
    }],
    tools=[tools.read_note, tools.save_score]
)

print(response.message.tool_calls)