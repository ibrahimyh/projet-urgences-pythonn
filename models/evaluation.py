# PROVISOIRE (Membre 4-NASSIM) : à remplacer par le groupe
from datetime import datetime

from sqlmodel import Field, SQLModel


class Evaluation(SQLModel, table=True):
    id_evaluation: int | None = Field(default=None, primary_key=True)
    id_passage: int
    id_questionnaire: int | None = None
    id_priorite: int
    date_evaluation: datetime | None = None