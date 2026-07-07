def add_message(role, content, messages):

    messages.append(
        {
            "role": role,
            "content": content
        }
    )

    return messages