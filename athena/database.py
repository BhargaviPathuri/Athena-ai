import ollama


def generate_sql(question):

    response = ollama.chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "system",
                "content": "You are an expert SQL developer. Return only SQL."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]


def explain_sql(query):

    response = ollama.chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "system",
                "content": "Explain SQL queries in simple language."
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    return response["message"]["content"]


def optimize_query(query):

    response = ollama.chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "system",
                "content": "Optimize SQL queries and suggest improvements."
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    return response["message"]["content"]


def connect_mysql():
    pass


def connect_postgresql():
    pass 