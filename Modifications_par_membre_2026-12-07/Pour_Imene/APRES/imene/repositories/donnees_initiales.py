from sqlmodel import Session, select
from dihia.database.database import engine
from imene.repositories.priorite import PrioriteDB


def initialiser_priorites():
    with Session(engine) as session:
        if session.exec(select(PrioriteDB)).first():
            return

        session .add_all([
            PrioriteDB(id_priorite=1, niveau="P1", description="Urgence vitale", couleur="rouge"),
            PrioriteDB(id_priorite=2, niveau="P2", description="Trés urgent", couleur="orange"),
            PrioriteDB(id_priorite=3, niveau="P3", description="Urgent", couleur="jaune"),
            PrioriteDB(id_priorite=4, niveau="P4", description="Non urgent", couleur="vert"),
        ])

        session.commit()



