# PROVISOIRE (Membre 4-NASSIM) : à remplacer par le groupe
from sqlmodel import Field, SQLModel


class Box(SQLModel, table=True):
    numero: int | None = Field(default=None, primary_key=True)
    libre: bool = True