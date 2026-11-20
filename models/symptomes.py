from sqlmodel import Field, Session, SQLModel, select


class Symptome(SQLModel, table=True):
    id_symptome: int | None = Field(default=None, primary_key=True)
    libelle: str
    description: str = ""

    # ---------- Validation ----------
    def verifier(self) -> None:
        if not self.libelle.strip():
            raise ValueError("Le libellé du symptôme est obligatoire.")

    # ---------- Méthodes d'instance ----------
    def ajouter_symptome(self, session: Session) -> "Symptome":
        self.verifier()
        # Éviter les doublons : même libellé (sans tenir compte des majuscules)
        existant = Symptome.obtenir_par_libelle(session, self.libelle)
        if existant is not None:
            raise ValueError(f"Le symptôme « {self.libelle} » existe déjà.")
        session.add(self)
        session.commit()
        session.refresh(self)
        return self

    def modifier_symptome(self, session: Session, **champs) -> "Symptome":
        for cle, valeur in champs.items():
            if cle == "id_symptome" or not hasattr(self, cle):
                raise ValueError(f"Champ invalide : {cle}")
            setattr(self, cle, valeur)
        self.verifier()
        session.add(self)
        session.commit()
        session.refresh(self)
        return self

    def supprimer_symptome(self, session: Session) -> None:
        session.delete(self)
        session.commit()

    # ---------- Méthodes de classe ----------
    @classmethod
    def obtenir(cls, session: Session, id_symptome: int) -> "Symptome | None":
        return session.get(cls, id_symptome)

    @classmethod
    def obtenir_par_libelle(cls, session: Session, libelle: str) -> "Symptome | None":
        requete = select(cls).where(cls.libelle == libelle.strip())
        return session.exec(requete).first()

    @classmethod
    def lister(cls, session: Session) -> list["Symptome"]:
        return list(session.exec(select(cls).order_by(cls.libelle)).all())

    def afficher_symptome(self) -> None:
        print(f"[{self.id_symptome}] {self.libelle} : {self.description}")