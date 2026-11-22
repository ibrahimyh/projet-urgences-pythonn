import sqlite3


def ouvrir_base(chemin):
    connexion = sqlite3.connect(chemin)
    connexion.execute("PRAGMA foreign_keys = ON")
    return connexion
