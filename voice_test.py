import ollama
from athena.voice import speak

question = input("You: ")

response = ollama.chat(
    model="qwen3:8b",
    messages=[
        {
            "role": "user",
            "content": question
        }
    ]
)

answer = response["message"]["content"]

print("\nAthena:")
print(answer)

speak(answer)