from sqlmodel import Session, SQLModel, create_engine

from box import Box
from consultation import Consultation
from consultation_enregistree import ConsultationEnregistree
from models.Passage import Passage
from models.patient import Patient  # noqa: F401

engine = create_engine("sqlite:///urgences.db")
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    en_cours = ConsultationEnregistree.lister_en_cours(session)
    if not en_cours:
        print("Aucune consultation en cours.")
    else:
        enregistrement = en_cours[0]
        passage = session.get(Passage, enregistrement.id_passage)
        box = Box.obtenir(session, enregistrement.id_box)
        consultation = Consultation.depuis_enregistrement(enregistrement, passage, box)
        if consultation.terminer():
            consultation.enregistrer(session)
            print("Consultation terminée, box libéré")