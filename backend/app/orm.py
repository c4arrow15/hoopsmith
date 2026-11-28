from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from .db import Base


class PlayerRows(Base):

    __tablename__ = "players"


    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    name: Mapped[str] = mapped_column(String)
    team: Mapped[str] = mapped_column(String)
    position: Mapped[str] = mapped_column(String)
    age: Mapped[int | None] = mapped_column(nullable=True)
    games_played: Mapped[int] = mapped_column()

    pts: Mapped[int] = mapped_column()
    reb: Mapped[int] = mapped_column()
    ast: Mapped[int] = mapped_column()
    stl: Mapped[int] = mapped_column()
    blk: Mapped[int] = mapped_column()
    tov: Mapped[int] = mapped_column()
    three_pm: Mapped[int] = mapped_column()
    fgm: Mapped[int] = mapped_column()
    fga: Mapped[int] = mapped_column()
    ftm: Mapped[int] = mapped_column()
    fta: Mapped[int] = mapped_column()


