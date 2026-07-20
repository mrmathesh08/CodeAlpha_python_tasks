# Basic Chatbot

def chatbot():
    print("=================================")
    print("      Welcome to Basic Chatbot")
    print("Type 'bye' to exit.")
    print("=================================")

    while True:
        user = input("\nYou: ").lower()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")
        elif user == "hi":
            print("Bot: Hello! How can I help you?")
        elif user == "how are you":
            print("Bot: I'm fine, thanks for asking!")
        elif user == "what is your name":
            print("Bot: My name is CodeAlpha Chatbot.")
        elif user == "who created you":
            print("Bot: I was created using Python.")
        elif user == "help":
            print("Bot: You can say hello, hi, how are you, or ask my name.")
        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
