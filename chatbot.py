print("🤖 Hello! I am your chatbot.")
print("Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi there! 😊")
    
    elif user_input == "how are you":
        print("Bot: I am just a program, but I am fine!")
    
    elif user_input == "your name":
        print("Bot: I am a simple Python chatbot.")
    
    elif user_input == "bye":
        print("Bot: Goodbye! 👋")
        break
    
    else:
        print("Bot: Sorry, I don't understand that.")