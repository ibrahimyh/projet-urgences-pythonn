from datetime import datetime


class Consultation:
    def __init__(self, passage, box):
        self.passage = passage
        self.box = box
        self.en_cours = False
        self.terminee = False
        self.heure_debut = None
        self.heure_fin = None
        self.enregistrement = None

    def demarrer(self):
        if self.en_cours or self.terminee:
            return False
        if getattr(self.passage, "statut", "EN_ATTENTE") != "EN_ATTENTE":
            return False
        if self.box.occuper():
            self.en_cours = True
            self.heure_debut = datetime.now()
            if hasattr(self.passage, "statut"):
                self.passage.statut = "EN_CONSULTATION"
            return True
        return False

    def terminer(self):
        if self.en_cours:
            self.box.liberer()
            self.en_cours = False
            self.terminee = True
            self.heure_fin = datetime.now()
            if hasattr(self.passage, "statut"):
                self.passage.statut = "TERMINE"
            return True
        return False

    def calculer_duree(self):
        if self.heure_debut is None or self.heure_fin is None:
            return None
        return self.heure_fin - self.heure_debut

    def enregistrer(self, session):
        from ibrahim.consultation_enregistree import ConsultationEnregistree

        if self.enregistrement is None:
            self.enregistrement = ConsultationEnregistree.depuis_consultation(self)
        self.enregistrement.heure_fin = self.heure_fin
        if self.terminee:
            self.passage.statut = "TERMINE"
        else:
            self.passage.statut = "EN_CONSULTATION"
        session.add(self.passage)
        session.add(self.box)
        return self.enregistrement.enregistrer(session)

    @classmethod
    def depuis_enregistrement(cls, enregistrement, passage, box):
        if enregistrement.id_passage != passage.id_passage:
            raise ValueError("Le passage ne correspond pas à la consultation.")
        if enregistrement.id_box != box.numero:
            raise ValueError("Le box ne correspond pas à la consultation.")
        consultation = cls(passage, box)
        consultation.heure_debut = enregistrement.heure_debut
        consultation.heure_fin = enregistrement.heure_fin
        consultation.en_cours = (
            enregistrement.heure_debut is not None and enregistrement.heure_fin is None
        )
        consultation.terminee = enregistrement.heure_fin is not None
        consultation.enregistrement = enregistrement
        return consultation
