from repositories.donnees_initiales import initialiser_priorites
from sqlmodel import Session,select
from database.database import engine
from repositories.priorite import PrioriteDB




if __name__ == "__main__":
    initialiser_priorites()
    with Session (engine) as session:
        for p in session.exec(select(PrioriteDB)).all():
            print(p.id_priorite, p.niveau, p.couleur)
