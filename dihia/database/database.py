from sqlmodel import SQLModel

from commun.raccordement import engine

from dihia.models.Passage import Passage
from dihia.models.patient import Patient
from dihia.models.symptomes import Symptome
from dihia.models.utilisateur import Utilisateur


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
