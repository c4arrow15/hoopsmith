import json
from pathlib import Path
from typing import Protocol

from sqlalchemy import select

from .db import SessionLocal
from .models import Player
from .orm import PlayerRows


class PlayerSource(Protocol):
    def get_players(self) -> list[Player]:
        ...


class PostgresPlayerSource:
    def get_players(self) -> list[Player]:
        with SessionLocal() as session:
            rows = session.scalars(select(PlayerRows)).all()
            return [Player.model_validate(row, from_attributes=True) for row in rows]


class MockPlayerSource:

    def __init__(self) -> None:
        self._path = Path(__file__).parent / "data" / "mock_players.json"
    
    def get_players(self) -> list[Player]:
        raw = json.loads(self._path.read_text())
        return [Player(**entry) for entry in raw]