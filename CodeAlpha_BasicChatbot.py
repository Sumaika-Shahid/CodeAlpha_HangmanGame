def chatbot():

    print("Chatbot: Hello! I am your basic chatbot")
    print("Type 'bye' anytime to exit.\n")

    while True:
        user = input("You: ").lower()

        if user in ["hello", "hi", "hey"]:
            print("Chatbot: Hi there!")

        elif user in ["how are you", "how are you doing"]:
            print("Chatbot: I'm fine, thanks!")

        elif user in ["what is your name", "your name"]:
            print("Chatbot: I am a simple rule-based chatbot.")

        elif user in ["who made you", "who created you"]:
            print("Chatbot: I was created using Python.")

        elif user in ["thank you", "thanks"]:
            print("Chatbot: You're welcome!")

        elif user in ["bye", "goodbye"]:
            print("Chatbot: Goodbye! Have a nice day")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")

# Run chatbot
chatbot()