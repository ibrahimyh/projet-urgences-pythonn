from sqlmodel import Session  # noqa: I001
from database.database import engine, create_db_and_tables
from models.patient import Patient
from models.Passage import Passage
from models.symptomes import Symptome

create_db_and_tables()

with Session(engine) as session:
    p = Patient(nom="Martin", prenom="Léa", adresse="12 rue X", num_tel="0612345678")
    p2=Patient(nom="Benmoussa", prenom="Dihia", adresse="rue...", num_tel="0612345678")
    p.ajouter_patient(session)
    p2.ajouter_patient(session)
    print(p.id_patient)

    #p.modifier_patient(session, adresse="5 avenue Y")
   # for r in Patient.rechercher(session, "Mar"):
       # r.afficherPatient()

with Session(engine) as session:
    patient = Patient.rechercher(session, "Mar")[0]
    passage = Passage(id_patient=patient.id_patient, motif="Douleur au bras")
    passage.ajouter_passage(session)
    print("Passage créé :", passage.id_passage, passage.date_arrivee, passage.heure_arrivee)

    for p in Passage.historique_patient(session, patient.id_patient):
        print(p.id_passage, p.motif, p.statut)

#-------------teste des symptomes-----------
with Session(engine) as session:
    for libelle, desc in [
        ("Fièvre", "Température élevée"),
        ("Toux", "Toux sèche ou grasse"),
        ("Douleur thoracique", "Douleur dans la poitrine"),
    ]:
        if Symptome.obtenir_par_libelle(session, libelle) is None:
            Symptome(libelle=libelle, description=desc).ajouter_symptome(session)

    for s in Symptome.lister(session):
        s.afficher_symptome()