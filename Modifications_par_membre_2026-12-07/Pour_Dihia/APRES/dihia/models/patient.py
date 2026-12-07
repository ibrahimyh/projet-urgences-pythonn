from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship, Session, SQLModel, select

if TYPE_CHECKING:
    from dihia.models.Passage import Passage


class Patient(SQLModel, table=True):
    id_patient: int | None = Field(default=None, primary_key=True)
    nom: str
    prenom: str
    adresse: str
    num_tel: str 
    passages: list["Passage"] = Relationship(back_populates="patient") #définir une relation bidirectionnelle.

    # ---------- Vérifier que le informations de patient sont valide avant l'enregistrement ----------
    def verifier(self) -> None:
       
        if not self.nom.strip():#.strip() Supprime les espaces au début et à la fin d'une chaîne de caractères.
            raise ValueError("Le nom est obligatoire.")
        if not self.prenom.strip():
            raise ValueError("Le prénom est obligatoire.")
        if not self.num_tel.replace(" ", "").isdigit():
            raise ValueError("Le numéro de téléphone ne doit contenir que des chiffres.")

    
    def ajouter_patient(self, session: Session) -> "Patient":
        self.verifier()
        session.add(self)#ajoute l'objet patient à la session
        session.commit()# valide les modifications et les enregistre dans la base de données.
        session.refresh(self)  # récupère id_patient généré
        return self

    def modifier_patient(self, session: Session, **champs) -> "Patient":
        
        for cle, valeur in champs.items():
            if not hasattr(self, cle) or cle == "id_patient":
                raise ValueError(f"Champ invalide : {cle}")
            setattr(self, cle, valeur)
        self.verifier()
        session.add(self)
        session.commit()
        session.refresh(self)
        return self

    def supprimer_patient(self, session: Session) -> None:
        session.delete(self)
        session.commit()

    # Recherche 
    @classmethod
    def obtenir(cls, session: Session, id_patient: int) -> "Patient | None":
        return session.get(cls, id_patient)

    @classmethod
    def rechercher(cls, session: Session, texte: str) -> list["Patient"]:
        requete = select(cls).where(
            (cls.nom.contains(texte)) | (cls.prenom.contains(texte))
        )
        return list(session.exec(requete).all())

    def afficherPatient(self) -> None:
        print(f"Nom: {self.nom} Prénom: {self.prenom} "
              f"Adresse: {self.adresse} Téléphone: {self.num_tel}")