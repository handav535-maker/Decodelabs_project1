# ==============================================================================
# Project 1: Rule-Based AI Chatbot
# Architecture: Deterministic Logic Skeleton (White Box Architecture)
# Powered by DecodeLabs (Batch 2026)
# ==============================================================================

# 1. KNOWLEDGE BASE: Dictionary with 5+ intents (Optimized for O(1) Constant Time Lookup)
responses = {
    'hello': 'Hi there! Welcome to DecodeLabs. How can I help you today?',
    'hi': 'Hello! Hope you are doing great. What can I assist you with?',
    'what is your name': 'I am the Rule-Based AI Chatbot built for Project 1.',
    'who created you': 'I was programmed by an AI Engineer intern at DecodeLabs.',
    'help': 'I can respond to basic greetings, identity questions, or exit commands. Try typing them!',
    'bye': 'Goodbye! Have a wonderful day ahead.',
    'exit': 'Exiting the system. Clean shutdown successful.'
}

print("=====================================================")
print("  DecodeLabs Rule-Based AI Chatbot Logic Skeleton     ")
print("=====================================================")
print("System Status: ONLINE. Type 'exit' or 'bye' to quit.\n")

# 2. INPUT LOOP: Continuous 'while' cycle (The Heartbeat mechanism)
while True:
    
    # Capture input raw feed
    raw_input = input('You: ')
    
    # 3. SANITIZATION: Handle case matching & extra whitespace normalization
    clean_input = raw_input.lower().strip()
    
    # 4. EXIT STRATEGY: Clean break command to terminate the infinite loop safely
    if clean_input == 'exit' or clean_input == 'bye':
        # Fetch the appropriate response before breaking out of the loop
        exit_message = responses.get(clean_input)
        print(f"Bot: {exit_message}")
        break
        
    # 5. FALLBACK MECHANISM: Atomic lookup + fallback handling using the .get() method
    # This replaces weak if-elif ladders with efficient hash map operations
    reply = responses.get(clean_input, 'I do not understand. (Fallback Triggered)')
    
    # Output presentation layer
    print(f"Bot: {reply}\n")
