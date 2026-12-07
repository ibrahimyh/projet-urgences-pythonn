from sqlmodel import Field,SQLModel

class PrioriteDB(SQLModel, table=True):
    __tablename__="priorite"
    id_priorite: int | None = Field(default=None,primary_key=True)
    niveau:str
    description:str
    couleur:str
