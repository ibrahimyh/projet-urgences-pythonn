import os
from pathlib import Path

from sqlmodel import Session, select

from ibrahim.base_donnees import creer_moteur, creer_tables


chemin = Path(os.environ.get("URGENCES_DB", Path(__file__).resolve().parents[1] / "urgences.db"))
engine = creer_moteur(chemin)


def preparer_application():
    from dihia.database.database import create_db_and_tables
    from imene.repositories.database import creer_base
    from imene.repositories.donnees_initiales import initialiser_priorites
    from ibrahim.box import Box
    from ibrahim.consultation_enregistree import ConsultationEnregistree

    create_db_and_tables()
    creer_base()
    creer_tables(engine)
    initialiser_priorites()
    with Session(engine) as session:
        if not session.exec(select(Box)).first():
            for numero in range(1, 5):
                session.add(Box(numero, salle="Salle " + str(numero), batiment="A"))
            session.commit()
