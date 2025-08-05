# npc/npc_engine.py

import random

# Global dictionary to store NPC memory (could be replaced later with a database)
npc_memory = {}

def generate_npc_response(npc_name: str, message: str) -> str:
    if npc_name not in npc_memory:
        npc_memory[npc_name] = []

    npc_memory[npc_name].append({"player": message})

    # You can use memory to customize future responses
    if "sword" in message.lower():
        reply = "Ah, you're looking for a sword? I may have something sharp for you."
    elif "job" in message.lower():
        reply = "Work, you say? There’s always something shady in the docks."
    elif len(npc_memory[npc_name]) > 3:
        reply = "You're quite the chatty one. What else can I help you with?"
    else:
        reply = random.choice([
            "Greetings, traveler.",
            "What brings you to my stall?",
            "Coins first, questions later.",
            "The forest hides many secrets."
        ])

    npc_memory[npc_name].append({"npc": reply})
    return reply
