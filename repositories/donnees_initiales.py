from sqlmodel import Session, select
from repositories.database import engine
from repositories.priorite import PrioriteDB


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



if __name__ == "__main__":
    initialiser_priorites()
    with Session (engine) as session:
        for p in session.exec(select(PrioriteDB)).all():
            print(p.id_priorite, p.niveau, p.couleur)

