import heapq
from datetime import datetime
from sqlmodel import select

from ibrahim.consultation import Consultation


class FileAttente:
    def __init__(self):
        self.passage = []
        self.ordre = 0

    @classmethod
    def charger(cls, session, classe_passage, classe_evaluation, classe_priorite):
        attente = cls()
        requete = select(classe_passage).where(classe_passage.statut == "EN_ATTENTE")
        requete = requete.order_by(
            classe_passage.date_arrivee, classe_passage.heure_arrivee, classe_passage.id_passage
        )
        for passage in session.exec(requete).all():
            requete_evaluation = select(classe_evaluation).where(classe_evaluation.id_passage == passage.id_passage)
            requete_evaluation = requete_evaluation.order_by(
                classe_evaluation.date_evaluation.desc(), classe_evaluation.id_evaluation.desc()
            )
            evaluation = session.exec(requete_evaluation).first()
            if evaluation is not None:
                priorite = session.get(classe_priorite, evaluation.id_priorite)
                if priorite is None:
                    raise ValueError("La priorité du passage " + str(passage.id_passage) + " est introuvable.")
                attente.ajouter_passage(passage, priorite.niveau)
        return attente

    def ajouter_passage(self, passage, priorite=4, arrivee=None):
        if getattr(passage, "statut", "EN_ATTENTE") != "EN_ATTENTE":
            raise ValueError("Seul un passage en attente peut être ajouté à la file.")
        if priorite in ("P1", "P2", "P3", "P4"):
            priorite = int(priorite[1])
        if type(priorite) is not int or priorite not in (1, 2, 3, 4):
            raise ValueError("La priorité doit être un entier de 1 à 4.")
        id_passage = getattr(passage, "id_passage", None)
        for element in self.passage:
            if element[3] is passage:
                raise ValueError("Ce passage est déjà dans la file d'attente.")
            if id_passage is not None and getattr(element[3], "id_passage", None) == id_passage:
                raise ValueError("Ce passage est déjà dans la file d'attente.")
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

    def lister_elements(self):
        return sorted(self.passage)

    def lister_passages(self):
        passages = []
        for element in self.lister_elements():
            passages.append(element[3])
        return passages

    def afficher_passages(self):
        for passage in self.lister_passages():
            print(passage)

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

    def prendre_en_charge(self, box, session=None):
        if not self.passage:
            return None
        passage = self.voir_prochain_passage()
        if hasattr(passage, "id_passage") and session is None:
            raise ValueError("Une session est nécessaire pour prendre en charge ce passage.")
        try:
            if session is not None:
                from ibrahim.consultation_enregistree import ConsultationEnregistree

                session.refresh(passage)
                session.refresh(box)
                enregistrement = ConsultationEnregistree.obtenir_par_passage(session, passage.id_passage)
                if enregistrement is not None:
                    raise ValueError("Ce passage possède déjà une consultation.")
            consultation = Consultation(passage, box)
            if not consultation.demarrer():
                return None
            if session is not None:
                consultation.enregistrer(session)
        except Exception:
            if session is not None:
                session.rollback()
            raise
        self.prochain_passage()
        return consultation
