import tools
from ollama import chat

messages = [
    {
        "role": "user",
        "content": "What do my notes say?"
    },
    {
        "role": "user",
        "content": "I got incorrect. Save my score."
    }
]
response = chat(
    model="qwen3:4b",
    messages=messages,
    tools=[tools.read_note, tools.save_score]
)
messages.append(response.message)

toolFunc = {
    "read_note": tools.read_note,
    "save_score": tools.save_score
}

for call in response.message.tool_calls or []:
    function = toolFunc[call.function.name]
    result = function(**call.function.arguments)
    messages.append({
        "role": "tool",
        "tool_name": call.function.name,
        "content": str(result)
    })
    print(call.function.name, call.function.arguments, "->", result)

final = chat(
    model="qwen3:4b",
    messages=messages,
    tools=[tools.read_note, tools.save_score]
)

print(final.message.content)