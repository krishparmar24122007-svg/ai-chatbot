from chatbot import ask_ai
from utils import save_chat

username =input("Enter your name: ")

while True:
    
    user = input("You: ")
    
    if user.lower() =="exit":
    
        break
    
    reply = ask_ai(user)
    
    print("AI:", reply)
    
    save_chat(username, user, reply)