from datetime import date, datetime, time
from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship, Session, SQLModel, select

if TYPE_CHECKING:
    
    from dihia.models.patient import Patient

STATUTS = ("EN_ATTENTE", "EN_CONSULTATION", "TERMINE")


class Passage(SQLModel, table=True):
    id_passage: int | None = Field(default=None, primary_key=True)
    id_patient: int = Field(foreign_key="patient.id_patient")
    motif: str
    statut: str = "EN_ATTENTE"
    date_arrivee: date = Field(default_factory=date.today)
    heure_arrivee: time = Field(
        default_factory=lambda: datetime.now().time().replace(microsecond=0))
    

   

    # Lien vers le patient 
    
    patient: "Patient" = Relationship(back_populates="passages")

    def verifier(self) -> None:
        if not self.motif.strip():
            raise ValueError("Le motif est obligatoire.")
        if self.statut not in STATUTS:
            raise ValueError(f"Statut invalide : {self.statut}")

    def ajouter_passage(self, session: Session) -> "Passage":
        self.verifier()
        session.add(self)
        session.commit()
        session.refresh(self)
        return self

    def modifier_passage(self, session: Session, **champs) -> "Passage":
        for cle, valeur in champs.items():
            if cle in ("id_passage", "id_patient") or not hasattr(self, cle):
                raise ValueError(f"Champ invalide : {cle}")
            setattr(self, cle, valeur)
        self.verifier()
        session.add(self)
        session.commit()
        session.refresh(self)
        return self

    @classmethod
    def historique_patient(cls, session: Session, id_patient: int) -> list["Passage"]:
        requete = (
            select(cls)
            .where(cls.id_patient == id_patient)
            .order_by(cls.date_arrivee.desc(), cls.heure_arrivee.desc())
        )
        return list(session.exec(requete).all())