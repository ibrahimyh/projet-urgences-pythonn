from sqlmodel import Field,SQLModel
from datetime import date, datetime

class Evaluation(SQLModel, table=True):
    __tablename__="evaluation"
    id_evaluation:int| None = Field(default=None,primary_key=True)
    id_passage: int = Field(foreign_key="passage.id_passage")
    id_questionnaire: int = 1 #il prend tjr la valeur 1
    id_priorite : int = Field(foreign_key="priorite.id_priorite")
    date_evaluation: datetime
    score:int
    
