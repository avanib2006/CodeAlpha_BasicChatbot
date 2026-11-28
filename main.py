
def get_response(user_input):
    message = user_input.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return "Hi! How can I help you?"

    elif "how are you" in message:
        return "I'm fine, thanks!"

    elif "what is your name" in message:
        return "I'm a Basic Chatbot."

    elif "help" in message:
        return "Sure! Tell me what you need help with."

    elif message in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that. Please try something else."


def main():
    print("Welcome to Basic Chatbot!")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("You: ")

        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            print("Chatbot:", get_response(user_input))
            break

        response = get_response(user_input)
        print("Chatbot:", response)


if __name__ == "__main__":
    main()
