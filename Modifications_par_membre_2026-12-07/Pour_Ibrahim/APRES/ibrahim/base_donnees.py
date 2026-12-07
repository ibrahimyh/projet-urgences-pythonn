from sqlmodel import SQLModel, create_engine
from sqlalchemy import event

from ibrahim.box import Box


def activer_cles_etrangeres(connexion, informations):
    connexion.execute("PRAGMA foreign_keys = ON")


def creer_moteur(chemin):
    moteur = create_engine("sqlite:///" + str(chemin))
    event.listen(moteur, "connect", activer_cles_etrangeres)
    return moteur


def creer_tables(moteur):
    SQLModel.metadata.create_all(moteur)
    for table in SQLModel.metadata.tables.values():
        for index in table.indexes:
            index.create(moteur, checkfirst=True)
