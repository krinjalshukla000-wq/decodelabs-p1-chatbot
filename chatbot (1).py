# ============================================================
#  DecodeLabs | AI Industrial Training | Batch 2026
#  Project 1  : Rule-Based AI Chatbot
#  Author     : Krinjal Shukla
#  Arch       : IPO Model (Input → Process → Output)
# ============================================================

# ── KNOWLEDGE BASE (Hash Map / Dictionary) ──────────────────
# O(1) lookup — no if-elif ladder (anti-pattern avoided)
RESPONSES = {
    # Greetings
    "hello"       : "Hey! I'm DecoBot. How can I help you today?",
    "hi"          : "Hi there! What can I do for you?",
    "hey"         : "Hey! What's up?",

    # Identity
    "who are you" : "I'm DecoBot — a rule-based AI chatbot built at DecodeLabs.",
    "what are you": "I'm a deterministic chatbot. Pure logic, zero hallucinations.",
    "your name"   : "My name is DecoBot. Built on rules, not randomness.",

    # Capability
    "what can you do" : "I can answer predefined questions, greet you, and tell you about AI basics.",
    "help"            : "Try asking: 'hello', 'who are you', 'what is ai', 'joke', or 'bye'.",

    # AI Education
    "what is ai"            : "AI is the simulation of human intelligence by machines using logic, data, and algorithms.",
    "what is machine learning": "ML is a subset of AI where systems learn from data instead of being explicitly programmed.",
    "what is a chatbot"     : "A chatbot is a program that simulates conversation. I'm a rule-based one — fully deterministic!",
    "rule based ai"         : "Rule-based AI uses hard-coded if-else logic. Transparent, safe, and zero hallucination risk.",
    "what is deep learning" : "Deep learning uses multi-layer neural networks to learn patterns from massive datasets.",

    # Small Talk
    "how are you"  : "I'm running at 100% efficiency. No bugs detected.",
    "good morning" : "Good morning! Ready to build something intelligent today?",
    "good night"   : "Good night! Don't forget to push your code before sleeping.",
    "joke"         : "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "thank you"    : "You're welcome! Keep building.",
    "thanks"       : "Anytime! That's what I'm here for.",

    # Exit
    "bye"          : "Goodbye! Keep coding. 🚀",
    "goodbye"      : "See you next time. Stay curious!",
    "quit"         : "Shutting down DecoBot. Bye!",
}

EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye"}
FALLBACK      = "I don't understand that yet. Type 'help' to see what I can do."


# ── PHASE 1 : INPUT & SANITIZATION ──────────────────────────
def sanitize(raw: str) -> str:
    """Normalize input: lowercase + strip whitespace."""
    return raw.lower().strip()


# ── PHASE 2 : PROCESS (Intent Matching) ─────────────────────
def get_response(clean_input: str) -> str:
    """O(1) dictionary lookup with fallback."""
    return RESPONSES.get(clean_input, FALLBACK)


# ── PHASE 3 : OUTPUT + HEARTBEAT LOOP ───────────────────────
def run_chatbot():
    print("=" * 50)
    print("  DecoBot — Rule-Based AI Chatbot")
    print("  DecodeLabs | Batch 2026")
    print("  Type 'help' for commands | 'exit' to quit")
    print("=" * 50)

    while True:                                  # Infinite loop (heartbeat)
        raw_input  = input("\nYou: ")            # Raw feed
        clean_input = sanitize(raw_input)        # Sanitization & normalization

        if not clean_input:                      # Empty input guard
            print("DecoBot: Please type something.")
            continue

        if clean_input in EXIT_COMMANDS:         # Kill command
            print(f"DecoBot: {RESPONSES.get(clean_input, 'Goodbye!')}")
            break                                # Clean exit

        response = get_response(clean_input)     # Intent matching
        print(f"DecoBot: {response}")            # Response generation


# ── ENTRY POINT ──────────────────────────────────────────────
if __name__ == "__main__":
    run_chatbot()
