import tools
from ollama import chat

messages = [
    {
        "role": "user",
        "content": "Read my notes. After you've seen them, record a correct answer."
    }
]

toolFunc = {
    "read_note": tools.read_note,
    "save_score": tools.save_score
}

while True:
    response = chat(
        model="qwen3:4b",
        messages=messages,
        tools=[tools.read_note, tools.save_score]
    )
    messages.append(response.message)

    if not response.message.tool_calls:
        print(response.message.content)
        break

    for call in response.message.tool_calls:
        function = toolFunc[call.function.name]
        result = function(**call.function.arguments)
        messages.append({
            "role": "tool",
            "tool_name": call.function.name,
            "content": str(result)
        })
        print(call.function.name, call.function.arguments, "->", result)