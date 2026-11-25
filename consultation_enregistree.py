from datetime import date, datetime
from sqlmodel import Field, SQLModel


class ConsultationEnregistree(SQLModel, table=True):
    __tablename__ = "consultation"

    id_consultation: int | None = Field(default=None, primary_key=True)
    id_passage: int = Field(foreign_key="passage.id_passage", unique=True)
    id_box: int = Field(foreign_key="box.numero")
    date_consultation: date
    heure_debut: datetime | None = None
    heure_fin: datetime | None = None
