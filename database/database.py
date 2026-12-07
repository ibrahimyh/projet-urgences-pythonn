from sqlmodel import SQLModel, create_engine

from models.Passage import Passage  # noqa: F401
from models.patient import Patient  #    # noqa: F401
from models.symptomes import Symptome  # noqa: F401
from  repositories.priorite import PrioriteDB # noqa: F401
from repositories.evaluation import Evaluation # noqa: F401
from repositories.reponse import ReponseDB # noqa: F401
# from repositories.donnees_initiales import initialiser_priorites  # noqa: F401


DATABASE_URL = "sqlite:///urgences.db"

engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False}
)

# Création des tables
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)