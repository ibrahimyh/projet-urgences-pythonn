from sqlmodel import SQLModel,create_engine
from  repositories.priorite import PrioriteDB
from repositories.evaluation import Evaluation
from repositories.reponse import ReponseDB
from models.patient import Patient
from models.Passage import Passage


engine = create_engine("sqlite:///urgences.db")


def creer_base():
    SQLModel.metadata.create_all(engine)

if __name__=="__main__":
    creer_base()
    print("base créér")