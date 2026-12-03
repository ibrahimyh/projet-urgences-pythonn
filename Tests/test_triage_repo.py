
from sqlmodel import Session

from models.patient import Patient
from models.Passage import Passage
from repositories.database import engine
from repositories.reponse import ReponseDB
from repositories.triage_repo import (
    enregistrer_evaluation,
    historique_passage,
    lire_historique_patient,
    reponses_evaluation,
)
from services.triage import charger_question, passer_evaluation

# Réponses "normales" aux 13 questions (score de 1 : seule la douleur faible compte)
NORMALES = {1: "Oui", 2: "Normale", 3: "Aucun", 4: "Non", 5: "Aucun",
            6: "Non", 7: "Faible", 8: "Non", 9: "Non", 10: "Non",
            11: "Non", 12: "Non", 13: "Non"}


# ---------------------------------------------------------------
# 1. Enregistrer puis relire (historique d'un passage)
# ---------------------------------------------------------------
def test_enregistrer_puis_relire():
    reponses = [ReponseDB(id_evaluation=0, id_question=1,
                          libelle_reponse="Difficile", points=10)]
    enregistrer_evaluation(id_passage=999, score=10, niveau="P2", reponses=reponses)

    historique = historique_passage(999)

    assert historique[0]["score"] == 10
    assert historique[0]["id_priorite"] == 2
    assert historique[0]["reponses"] == [(1, "Difficile", 10)]


def test_historique_passage_plusieurs_evaluations():
    enregistrer_evaluation(996, 3, "P4", [
        ReponseDB(id_evaluation=0, id_question=7, libelle_reponse="Faible", points=1)])
    enregistrer_evaluation(996, 12, "P2", [
        ReponseDB(id_evaluation=0, id_question=2, libelle_reponse="Difficile", points=10)])

    historique = historique_passage(996)

    assert len(historique) >= 2
    assert historique[0]["score"] == 12     # la plus récente en premier
    assert historique[1]["score"] == 3


def test_historique_passage_vide():
    assert historique_passage(123456) == []   # un passage sans évaluation


# ---------------------------------------------------------------
# 2. Calcul + enregistrement (passer_evaluation)
# ---------------------------------------------------------------
def test_passer_evaluation_p1_arret_anticipe():
    questions = charger_question()
    resultat = passer_evaluation(998, questions, {1: "Inconscient", 2: "Normale"})

    assert resultat["score"] == 15
    assert resultat["priorite"] == "P1"
    # arrêt après la 1re question : une seule réponse enregistrée
    assert len(reponses_evaluation(resultat["id_evaluation"])) == 1


def test_passer_evaluation_p2_toutes_les_questions():
    questions = charger_question()
    reponses = dict(NORMALES)
    reponses[2] = "Difficile"                 # +10 ; la douleur faible ajoute 1
    resultat = passer_evaluation(997, questions, reponses)

    assert resultat["score"] == 11
    assert resultat["priorite"] == "P2"
    assert len(reponses_evaluation(resultat["id_evaluation"])) == 13


# ---------------------------------------------------------------
# 3. Historique d'un patient (dépend du code du Membre 1)
# ---------------------------------------------------------------
def test_lire_historique_patient():
    with Session(engine) as session:
        # À ADAPTER : remplis les champs de la classe Patient (voir models/patient.py)
        patient = Patient(
            nom="TestHistorique",
            prenom="Alice",
            adresse="10 rue de Paris",
            num_tel="0612345678",
        )       
        session.add(patient)
        session.flush()                                   # donne son numéro au patient

        passage = Passage(id_patient=patient.id_patient, motif="Test")
        session.add(passage)
        session.flush()
        id_passage = passage.id_passage                   # on le garde avant le commit
        session.commit()

    enregistrer_evaluation(id_passage, 10, "P2", [
        ReponseDB(id_evaluation=0, id_question=2, libelle_reponse="Difficile", points=10)])

    historique = lire_historique_patient("TestHistorique")

    assert len(historique) >= 1
    assert any(h["evaluation"].score == 10 for h in historique)
    assert any(h["reponses"][0].libelle_reponse == "Difficile" for h in historique)


# ---------------------------------------------------------------
# Lancement : python -m Tests.test_triage_repo
# ---------------------------------------------------------------
if __name__ == "__main__":
    tests = [f for nom, f in list(globals().items()) if nom.startswith("test_")]
    for t in tests:
        t()
        print("OK  ", t.__name__)
    print(f"\n{len(tests)} tests réussis")