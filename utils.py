def save_chat(user,message,reply):
    with open("data/chat_history.txt", "a") as file:
        file.write(f"You: {message}\n")
        file.write(f"AI: {reply}\n")