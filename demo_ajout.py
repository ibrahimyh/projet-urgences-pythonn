from sqlmodel import Session, SQLModel, create_engine

from models.Passage import Passage
from models.patient import Patient

engine = create_engine("sqlite:///urgences.db")
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    patient = Patient(
        nom="Test", prenom="Demo", adresse="1 rue Test", num_tel="0600000000"
    ).ajouter_patient(session)
    Passage(
        id_patient=patient.id_patient, motif="douleur", statut="EN_ATTENTE"
    ).ajouter_passage(session)
    print("Passage ajouté")