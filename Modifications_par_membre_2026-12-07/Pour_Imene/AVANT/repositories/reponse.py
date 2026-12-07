from sqlmodel import SQLModel,Field
class ReponseDB(SQLModel,table=True):
    __tablename__="reponse"
    id_reponse:int | None=Field(default=None,primary_key=True)
    id_evaluation:int =Field(foreign_key="evaluation.id_evaluation")
    id_question:int 
    libelle_reponse:str
    points:int 