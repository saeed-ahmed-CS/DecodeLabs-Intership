"""
Project 1: Rule-Based AI Chatbot (Dictionary Version)
Uses a dictionary (knowledge base) for instant lookup instead of if-elif.
"""

# Knowledge base: key = user input, value = chatbot response
responses = {
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! What can I do for you?",
    "how are you": "I'm just a program, but I'm running great! How about you?",
    "your name": "I'm RuleBot, your friendly rule-based chatbot.",
    "thanks": "You're welcome!",
    "help": "You can ask me things like 'hi', 'how are you', or 'your name'. Type 'bye' to exit."
}

# Exit commands kept separate, since they need special handling (break the loop)
exit_commands = ["bye", "exit", "quit", "goodbye"]


def main():
    print("RuleBot: Hi! I'm a rule-based chatbot. Type 'bye' to exit.")

    while True:  # Step 1: continuous input loop
        raw_input = input("You: ")
        clean_input = raw_input.lower().strip()  # Step 2: sanitization

        if clean_input in exit_commands:  # Step 5: exit strategy
            print("RuleBot: Goodbye! Have a great day.")
            break

        # Step 4: lookup in dictionary, with fallback if not found
        reply = responses.get(clean_input, "Sorry, I didn't understand that. Type 'help' to see what I can do.")
        print(f"RuleBot: {reply}")


if __name__ == "__main__":
    main()