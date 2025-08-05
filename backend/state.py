from typing import List, Dict

class GameState:
    def __init__(self, player_name: str):
        self.player_name = player_name
        self.inventory: List[str] = []
        self.choices: List[str] = []
        self.npc_memory: Dict[str, str] = {}

    def to_string(self) -> str:
        state = f"Player: {self.player_name}\n"
        state += f"Inventory: {', '.join(self.inventory) if self.inventory else 'None'}\n"
        state += f"Choices made: {', '.join(self.choices) if self.choices else 'None'}\n"
        if self.npc_memory:
            state += "NPCs interacted with:\n"
            for npc, summary in self.npc_memory.items():
                state += f"- {npc}: {summary}\n"
        return state
