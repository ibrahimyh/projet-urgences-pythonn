from sqlmodel import Session, SQLModel, create_engine

from models.box import Box
from models.evaluation import Evaluation
from models.Passage import Passage
from models.patient import Patient
from models.priorite import Priorite

engine = create_engine("sqlite:///urgences.db")
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    for numero, niveau in enumerate(["P1", "P2", "P3", "P4"], start=1):
        session.add(Priorite(id_priorite=numero, niveau=niveau))
    session.add(Box(libre=False))
    session.add(Box(libre=True))
    session.add(Box(libre=True))
    session.commit()

    donnees = [
        ("EN_ATTENTE", 1),
        ("EN_ATTENTE", 2),
        ("EN_CONSULTATION", 1),
        ("TERMINE", 3),
    ]
    for statut, id_priorite in donnees:
        patient = Patient(
            nom="Test", prenom="Demo", adresse="1 rue Test", num_tel="0600000000"
        ).ajouter_patient(session)
        passage = Passage(
            id_patient=patient.id_patient, motif="demo", statut=statut
        ).ajouter_passage(session)
        session.add(Evaluation(id_passage=passage.id_passage, id_priorite=id_priorite))
    session.commit()
    print("Données de démonstration ajoutées")