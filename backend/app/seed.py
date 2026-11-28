import json
from pathlib import Path

from .db import SessionLocal
from .orm import PlayerRows


path = Path(__file__).parent / "data" / "mock_players.json"
players = json.loads(path.read_text())

with SessionLocal() as session:
    for entry in players:
        session.merge(PlayerRows(**entry))
    session.commit()

print(f"Loaded {len(players)} players")