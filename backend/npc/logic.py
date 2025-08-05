def generate_npc_response(message: str) -> str:
    message = message.lower()
    
    if "magic" in message:
        return "Ah, a seeker of magic. It always comes at a price."
    elif "hello" in message or "hi" in message:
        return "Greetings, traveler. What brings you here?"
    elif "price" in message:
        return "The price is often more than gold. Are you prepared?"
    elif "who" in message:
        return "I am the keeper of ancient secrets. Few know my name."
    elif "where" in message:
        return "I dwell in the ruins of the forgotten library."
    else:
        return "Interesting... tell me more."
