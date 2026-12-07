from sqlmodel import Field, SQLModel, select


class Box(SQLModel, table=True):
    numero: int = Field(primary_key=True)
    libre: bool = True

    def __init__(self, numero, libre=True):
        super().__init__(numero=numero, libre=libre)
    salle: str = ""
    batiment: str = ""

    def __init__(self, numero, libre=True, salle="", batiment=""):
        super().__init__(numero=numero, libre=libre, salle=salle, batiment=batiment)

    def occuper(self):
        if self.libre:
            self.libre = False
            return True
        return False

    def liberer(self):
        self.libre = True

    def enregistrer(self, session):
        session.add(self)
        session.commit()
        session.refresh(self)
        return self

    @classmethod
    def obtenir(cls, session, numero):
        return session.get(cls, numero)

    @classmethod
    def lister(cls, session):
        requete = select(cls).order_by(cls.numero)
        resultat = session.exec(requete)
        return resultat.all()


def trouver_box_libre(boxes):
    for box in boxes:
        if box.libre:
            return box
    return None
