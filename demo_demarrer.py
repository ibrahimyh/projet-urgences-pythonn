from sqlmodel import Session, SQLModel, create_engine, select

from box import Box
from consultation import Consultation
from consultation_enregistree import ConsultationEnregistree  # noqa: F401
from models.Passage import Passage
from models.patient import Patient  # noqa: F401

engine = create_engine("sqlite:///urgences.db")
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    passage = session.exec(
        select(Passage).where(Passage.statut == "EN_ATTENTE")
    ).first()
    box = Box.obtenir(session, 2)

    if passage is None or box is None:
        print("Aucun passage en attente, ou le box 2 n'existe pas.")
    else:
        consultation = Consultation(passage, box)
        if consultation.demarrer():
            consultation.enregistrer(session)
            print("Consultation démarrée dans le box 2")
        else:
            print("Impossible de démarrer : le box 2 est déjà occupé.")