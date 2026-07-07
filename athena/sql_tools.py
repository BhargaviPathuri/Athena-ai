from athena.llm import ask_llm

def generate_sql(user_request):

    messages = [
        {
            "role": "system",
            "content": """
            You are an expert SQL engineer.

            Convert business requests into SQL queries.

            Return:
            1. SQL Query
            2. Explanation
            """
        },
        {
            "role": "user",
            "content": user_request
        }
    ]

    return ask_llm(messages)