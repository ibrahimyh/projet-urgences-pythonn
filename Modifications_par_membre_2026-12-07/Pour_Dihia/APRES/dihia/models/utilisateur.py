
from datetime import UTC, datetime

import bcrypt
from sqlmodel import Field, Session, SQLModel, select


class Utilisateur(SQLModel, table=True):
    id_utilisateur:int |None = Field(
        default=None, primary_key=True
    )
    nom: str
    prenom: str
    email: str = Field(index=True, unique=True)
    mot_de_passe: str
    role: str = "PERSONNEL"
    actif: bool = True
    date_creation: datetime = Field(
    default_factory=lambda: datetime.now(UTC))
    
    
    def verifier(self):
        if not self.nom or not self.prenom:
            raise ValueError("Le nom et le prénom sont obligatoires.")

        if not self.email or "@" not in self.email:
            raise ValueError("Adresse e-mail invalide.")

        if self.role not in ["ADMIN", "PERSONNEL"]:
            raise ValueError("Rôle invalide.")

    
    @staticmethod
    def hacher_mot_de_passe(mot_de_passe):
        return bcrypt.hashpw(
            mot_de_passe.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

    # Vérifier un mot de passe
    @staticmethod
    def verifier_mot_de_passe(mot_de_passe, mot_de_passe_hache):
        return bcrypt.checkpw(
            mot_de_passe.encode("utf-8"),
            mot_de_passe_hache.encode("utf-8")
        )

    """le premier compte créer aura automatiquement le role admin , les autre ont le role personnel 
    et c'est que l'admin qui peut créer des nouveau compte pour éviter de  donner
      accès à l'application à des personnes non autorisées """
    def ajouter_utilisateur(self,session: Session,mot_de_passe,utilisateur_connecte=None):
        self.verifier()

        premier_utilisateur = session.exec(
            select(Utilisateur)
        ).first()

    
        if premier_utilisateur is None:
            self.role = "ADMIN"

        else:
            Utilisateur.verifier_admin(utilisateur_connecte)
            self.role = "PERSONNEL"

        utilisateur_existant = session.exec(
            select(Utilisateur).where(
            Utilisateur.email == self.email
            )
        ).first()

        if utilisateur_existant:
            raise ValueError("Cette adresse e-mail existe déjà.")

        self.mot_de_passe = self.hacher_mot_de_passe(mot_de_passe)

        session.add(self)
        session.commit()
        session.refresh(self)
       

    @staticmethod
    def se_connecter(session: Session, email, mot_de_passe):
        utilisateur = session.exec(
            select(Utilisateur).where(
                Utilisateur.email == email
            )
        ).first()

        if utilisateur is None or not utilisateur.actif:
            return None

        if Utilisateur.verifier_mot_de_passe(
            mot_de_passe, utilisateur.mot_de_passe
        ):
            return utilisateur

        return None

    # Obtenir un utilisateur par son identifiant
    @staticmethod
    def obtenir(session: Session, id_utilisateur):
        return session.get(Utilisateur, id_utilisateur)

    # Lister les utilisateurs
    @staticmethod
    def lister(session: Session):
        return session.exec(
            select(Utilisateur).order_by(Utilisateur.nom)
        ).all()

    """la méthode ne permet pas de modifier le role
     l'admin et le personnel ont tout les deux le droit de modification
      on vérifie que l'utilisateur modifie sont propre compte  """
    def modifier_utilisateur(self,session: Session,utilisateur_connecte):
        if self.id_utilisateur != utilisateur_connecte.id_utilisateur:
            Utilisateur.verifier_admin(utilisateur_connecte)

        utilisateur = session.get(Utilisateur, self.id_utilisateur)

        if utilisateur is None:
            raise ValueError("Utilisateur introuvable.")

        self.verifier()

        email_existant = session.exec(
            select(Utilisateur).where(
            Utilisateur.email == self.email,
            Utilisateur.id_utilisateur != self.id_utilisateur
        )
        ).first()

        if email_existant:
            raise ValueError("Cette adresse e-mail est déjà utilisée.")

        utilisateur.nom = self.nom
        utilisateur.prenom = self.prenom
        utilisateur.email = self.email

        session.add(utilisateur)
        session.commit()
        session.refresh(utilisateur)
    """la méthode changer_mot_de_passe permet à l'utilisateur de cahnger son mot de passe
    on demande l'ancien mot de passe avant d'accepter le noveau 
    """
    
    def changer_mot_de_passe(self,session: Session,ancien_mot_de_passe,nouveau_mot_de_passe):
        utilisateur = session.get(Utilisateur, self.id_utilisateur)

        if utilisateur is None:
            raise ValueError("Utilisateur introuvable.")

        if not self.verifier_mot_de_passe(
        ancien_mot_de_passe,
        utilisateur.mot_de_passe
        ):
            raise ValueError("Ancien mot de passe incorrect.")

        utilisateur.mot_de_passe = self.hacher_mot_de_passe(
        nouveau_mot_de_passe
        )

        session.add(utilisateur)
        session.commit()

    
    
    

    """C'est que l'admin qui peut désactiver un compte 
    et on ne peut pas désactiver le compte admin """
    
    def desactiver(self, session: Session, utilisateur_connecte):
        Utilisateur.verifier_admin(utilisateur_connecte)

        utilisateur = session.get(Utilisateur, self.id_utilisateur)

        if utilisateur is None:
            raise ValueError("Utilisateur introuvable.")

        if utilisateur.role == "ADMIN" and utilisateur.actif:
            admins_actifs = session.exec(
            select(Utilisateur).where(
                Utilisateur.role == "ADMIN",
                Utilisateur.actif == True
            )
        ).all()

            if len(admins_actifs) <= 1:
                raise ValueError(
                "Impossible de désactiver le dernier administrateur actif."
            )

        utilisateur.actif = False
        session.add(utilisateur)
        session.commit()
        session.refresh(utilisateur)


    # Supprimer un compte fonction pour l'admin seulement
    def supprimer_utilisateur(self,session: Session,utilisateur_connecte):
        Utilisateur.verifier_admin(utilisateur_connecte)

        utilisateur = session.get(Utilisateur, self.id_utilisateur)

        if utilisateur is None:
            raise ValueError("Utilisateur introuvable.")

        if utilisateur.role == "ADMIN":
            admins = session.exec(
            select(Utilisateur).where(
                Utilisateur.role == "ADMIN"
            )
        ).all()

            if len(admins) <= 1:
                raise ValueError(
                "Impossible de supprimer le dernier administrateur."
            )

        session.delete(utilisateur)
        session.commit()
    

    # Vérifier le rôle
    def est_admin(self):
        return self.role == "ADMIN"

    def est_personnel(self):
        return self.role == "PERSONNEL"
    
    """fonctionalité gérer par l'admin """
    def activer(self, session: Session, utilisateur_connecte):
        Utilisateur.verifier_admin(utilisateur_connecte)

        utilisateur = session.get(Utilisateur, self.id_utilisateur)

        if utilisateur is None:
            raise ValueError("Utilisateur introuvable.")

        utilisateur.actif = True
        session.add(utilisateur)
        session.commit()

    @staticmethod
    def verifier_admin(utilisateur_connecte):
        if utilisateur_connecte is None or not utilisateur_connecte.est_admin():
            raise PermissionError(
            "Accès refusé : seuls les administrateurs peuvent effectuer cette action."
        )

    
    def reinitialiser_mot_de_passe(self,session: Session,nouveau_mot_de_passe,utilisateur_connecte):
        Utilisateur.verifier_admin(utilisateur_connecte)

        if self.id_utilisateur == utilisateur_connecte.id_utilisateur:
            raise ValueError(
            "Utilisez le changement personnel de mot de passe."
        )

        utilisateur = session.get(Utilisateur, self.id_utilisateur)

        if utilisateur is None:
            raise ValueError("Utilisateur introuvable.")

        utilisateur.mot_de_passe = self.hacher_mot_de_passe(
        nouveau_mot_de_passe
    )

        session.add(utilisateur)
        session.commit()

