# PROVISOIRE (Membre 4-NASSIM) : à remplacer par le groupe
from sqlmodel import Field, SQLModel


class Priorite(SQLModel, table=True):
    id_priorite: int | None = Field(default=None, primary_key=True)
    niveau: str
    description: str = ""
    couleur: str = ""