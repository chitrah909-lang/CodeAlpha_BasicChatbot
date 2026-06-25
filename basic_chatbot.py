def chatbot():
    # Start the chatbot and keep it running until the user types 'bye'.
    print("Welcome to the Basic Rule-Based Chatbot!")
    print("You can type 'hello', 'how are you', or 'bye'.")

    while True:
        # Read user input and convert it to lowercase for case-insensitive matching.
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi!")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user_input == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: I don't understand that.")


# Run the chatbot function when this script is executed.
if __name__ == "__main__":
    chatbot()


# Example conversations:
#
# 1)
# You: hello
# Bot: Hi!
# You: how are you
# Bot: I'm fine, thanks!
# You: bye
# Bot: Goodbye!
#
# 2)
# You: HELLO
# Bot: Hi!
# You: How are you
# Bot: I'm fine, thanks!
# You: thanks
# Bot: I don't understand that.
# You: bye
# Bot: Goodbye!