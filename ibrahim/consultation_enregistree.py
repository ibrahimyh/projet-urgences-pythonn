from datetime import date
from pydantic import NaiveDatetime
from sqlalchemy import Index, text
from sqlmodel import Field, SQLModel, select


class ConsultationEnregistree(SQLModel, table=True):
    __tablename__ = "consultation"
    __table_args__ = (
        Index(
            "un_box_une_consultation_en_cours",
            "id_box",
            unique=True,
            sqlite_where=text("heure_debut IS NOT NULL AND heure_fin IS NULL"),
        ),
    )

    id_consultation: int | None = Field(default=None, primary_key=True)
    id_passage: int = Field(foreign_key="passage.id_passage", unique=True)
    id_box: int = Field(foreign_key="box.numero")
    date_consultation: date
    heure_debut: NaiveDatetime | None = None
    heure_fin: NaiveDatetime | None = None

    def enregistrer(self, session):
        session.add(self)
        session.commit()
        return self

    @classmethod
    def obtenir(cls, session, id_consultation):
        return session.get(cls, id_consultation)

    @classmethod
    def obtenir_par_passage(cls, session, id_passage):
        requete = select(cls).where(cls.id_passage == id_passage)
        resultat = session.exec(requete)
        return resultat.first()

    @classmethod
    def lister_en_cours(cls, session):
        requete = select(cls).where(
            cls.heure_debut.is_not(None), cls.heure_fin.is_(None)
        )
        resultat = session.exec(requete)
        return resultat.all()

    @classmethod
    def depuis_consultation(cls, consultation):
        id_passage = getattr(consultation.passage, "id_passage", None)
        if id_passage is None:
            raise ValueError("Le passage doit avoir un identifiant dans la base.")
        if consultation.heure_debut is None:
            raise ValueError("La consultation doit avoir démarré.")
        return cls(
            id_passage=id_passage,
            id_box=consultation.box.numero,
            date_consultation=consultation.heure_debut.date(),
            heure_debut=consultation.heure_debut,
            heure_fin=consultation.heure_fin,
        )
