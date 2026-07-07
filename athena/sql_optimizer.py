from athena.llm import ask_llm

def optimize_sql(query):

    messages = [
        {
            "role": "system",
            "content": """
            You are a Senior Database Performance Engineer.

            Optimize SQL.

            Return:

            Problems

            Better Query

            Index Suggestions

            Time Complexity Improvements
            """
        },
        {
            "role": "user",
            "content": query
        }
    ]

    return ask_llm(messages)