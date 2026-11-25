from datetime import datetime


class Consultation:
    def __init__(self, passage, box):
        self.passage = passage
        self.box = box
        self.en_cours = False
        self.terminee = False
        self.heure_debut = None
        self.heure_fin = None

    def demarrer(self):
        if self.en_cours or self.terminee:
            return False
        if self.box.occuper():
            self.en_cours = True
            self.heure_debut = datetime.now()
            return True
        return False

    def terminer(self):
        if self.en_cours:
            self.box.liberer()
            self.en_cours = False
            self.terminee = True
            self.heure_fin = datetime.now()
            return True
        return False

    def calculer_duree(self):
        if self.heure_debut is None or self.heure_fin is None:
            return None
        return self.heure_fin - self.heure_debut
