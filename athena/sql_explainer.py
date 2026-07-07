from athena.llm import ask_llm

def explain_sql(query):

    messages = [
        {
            "role": "system",
            "content": """
            You are an expert SQL tutor.

            Explain SQL in beginner-friendly language.

            Include:
            - Purpose
            - Tables
            - Joins
            - WHERE conditions
            - Performance notes
            """
        },
        {
            "role": "user",
            "content": query
        }
    ]

    return ask_llm(messages)