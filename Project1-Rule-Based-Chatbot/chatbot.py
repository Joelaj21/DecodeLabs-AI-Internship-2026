# Project 1: Rule-Based AI Chatbot
# DecodeLabs Industrial Training | Batch 2026

# Knowledge Base (Dictionary approach - O(1) lookup)
responses = {
    "hello": "Hi there! Welcome to DecodeLabs AI Assistant!",
    "hi": "Hello! How can I help you today?",
    "how are you": "I'm a bot, but I'm functioning at 100%!",
    "what is ai": "AI is the simulation of human intelligence by machines.",
    "bye": "Goodbye! Keep coding!",
    "help": "I can answer questions about AI. Try: 'what is ai', 'hello', 'bye'",
    "what can you do": "I can chat, answer basic AI questions, and keep you company!",
    "who made you": "I was built by an AI Engineer intern at DecodeLabs!",
}

def get_response(user_input):
    # Phase 1: Sanitization
    clean_input = user_input.lower().strip()
    
    # Phase 2: Exit Strategy
    if clean_input in ["exit", "quit"]:
        print("Bot: Goodbye! Session ended.")
        return None
    
    # Phase 3: Lookup with fallback (O(1) performance)
    reply = responses.get(clean_input, "I don't understand that yet. Try 'help'.")
    return reply

def main():
    print("=" * 40)
    print("   DecodeLabs AI Chatbot - Project 1")
    print("=" * 40)
    print("Type 'exit' to quit.\n")
    
    # Heartbeat: The Infinite Loop
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        if response is None:
            break
        print(f"Bot: {response}\n")

if __name__ == "__main__":
    main()