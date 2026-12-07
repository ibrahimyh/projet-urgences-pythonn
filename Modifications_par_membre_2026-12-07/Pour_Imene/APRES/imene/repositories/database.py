from sqlmodel import SQLModel

from commun.raccordement import engine

from imene.repositories.priorite import PrioriteDB
from imene.repositories.evaluation import Evaluation
from imene.repositories.reponse import ReponseDB
from dihia.models.patient import Patient
from dihia.models.Passage import Passage


def creer_base():
    SQLModel.metadata.create_all(engine)


if __name__ == "__main__":
    creer_base()
    print("base créér")
