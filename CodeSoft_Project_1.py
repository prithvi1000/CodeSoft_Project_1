print("Welcome to Chatbot!")
print("Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hi" or user == "hello":
        print("Bot: Hello! How can I help you?")

    elif "how are you" in user:
        print("Bot: I am fine. Thank you!")

    elif "your name" in user:
        print("Bot: My name is ChatBot.")

    elif "weather" in user:
        print("Bot: I cannot check live weather.")

    elif "study" in user:
        print("Bot: Study helps us gain knowledge.")

    elif "hobby" in user:
        print("Bot: Reading and sports are good hobbies.")

    elif "thank you" in user or "thanks" in user:
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand.")