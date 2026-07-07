import ollama

def ask_llm(messages):

    response = ollama.chat(
        model="qwen3:8b",
        messages=messages
    )

    return response["message"]["content"]