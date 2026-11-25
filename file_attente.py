import heapq
from datetime import datetime

from consultation import Consultation


class FileAttente:
    def __init__(self):
        self.passage = []
        self.ordre = 0

    def ajouter_passage(self, passage, priorite=4, arrivee=None):
        if type(priorite) is not int or priorite not in (1, 2, 3, 4):
            raise ValueError("La priorité doit être un entier de 1 à 4.")
        if arrivee is None:
            if hasattr(passage, "date_arrivee") and hasattr(passage, "heure_arrivee"):
                arrivee = datetime.combine(passage.date_arrivee, passage.heure_arrivee)
            else:
                arrivee = datetime.now()
        if not isinstance(arrivee, datetime) or arrivee.tzinfo is not None:
            raise ValueError("L'arrivée doit être une date datetime sans fuseau horaire.")
        element = (priorite, arrivee, self.ordre, passage)
        heapq.heappush(self.passage, element)
        self.ordre += 1

    def afficher_passages(self):
        for element in sorted(self.passage):
            print(element[3])

    def voir_prochain_passage(self):
        if self.passage:
            element = self.passage[0]
            return element[3]
        return None

    def prochain_passage(self):
        if self.passage:
            element = heapq.heappop(self.passage)
            return element[3]
        return None

    def retirer_passage(self, passage):
        for element in self.passage:
            if element[3] == passage:
                self.passage.remove(element)
                heapq.heapify(self.passage)
                return True
        return False

    def prendre_en_charge(self, box):
        if not self.passage:
            return None
        passage = self.voir_prochain_passage()
        consultation = Consultation(passage, box)
        if consultation.demarrer():
            self.prochain_passage()
            return consultation
        return None
