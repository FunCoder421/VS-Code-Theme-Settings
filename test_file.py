# Test Python File
import asyncio

class PlayerManager:
    MAX_PLAYERS = 50

    def __init__(self, server_name: str):
        self.server_name = server_name
        self.players = []

    async def add_player(self, username: str, level: int):
        player_data = {
            "username": username,
            "level": level
        }

        self.players.append(player_data)

        print(f"Added {username}")
