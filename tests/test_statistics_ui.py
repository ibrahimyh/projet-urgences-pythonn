from datetime import date, datetime, time

from box import Box
from consultation_enregistree import ConsultationEnregistree
from sqlmodel import Session, SQLModel, create_engine

from models.evaluation import Evaluation
from models.Passage import Passage
from models.patient import Patient  # noqa: F401  (Passage est lié à Patient)
from models.priorite import Priorite
from services.statistics import (
    average_wait_time,
    box_occupancy,
    consultations_summary,
    count_by_priority,
    count_by_status,
    refresh_dashboard,
)
from ui.formatting import couleur_priorite, texte_dashboard, couleur_tk, duree_lisible
from ui.navigation import Navigator


def creer_session():
    engine = create_engine("sqlite://")  # base temporaire, en mémoire
    SQLModel.metadata.create_all(engine)
    return Session(engine)


def ajouter(session, statut):
    session.add(Passage(id_patient=1, motif="test", statut=statut))
    session.commit()


def test_base_vide():
    session = creer_session()
    assert count_by_status(session) == {
        "EN_ATTENTE": 0,
        "EN_CONSULTATION": 0,
        "TERMINE": 0,
    }


def test_avec_des_passages():
    session = creer_session()
    ajouter(session, "EN_ATTENTE")
    ajouter(session, "EN_ATTENTE")
    ajouter(session, "TERMINE")

    assert count_by_status(session) == {
        "EN_ATTENTE": 2,
        "EN_CONSULTATION": 0,
        "TERMINE": 1,
    }


def test_boxes_aucun_box():
    session = creer_session()
    assert box_occupancy(session) == {"total": 0, "occupes": 0, "libres": 0, "taux": 0.0}


def test_boxes_avec_des_boxes():
    session = creer_session()
    session.add(Box(numero=1, libre=False))
    session.add(Box(numero=2, libre=True))
    session.add(Box(numero=3, libre=True))
    session.add(Box(numero=4, libre=True))
    session.commit()

    assert box_occupancy(session) == {"total": 4, "occupes": 1, "libres": 3, "taux": 0.25}


def test_priorites_base_vide():
    session = creer_session()
    assert count_by_priority(session) == {"P1": 0, "P2": 0, "P3": 0, "P4": 0}


def test_priorites_avec_des_evaluations():
    session = creer_session()
    session.add(Priorite(id_priorite=1, niveau="P1"))
    session.add(Priorite(id_priorite=2, niveau="P2"))
    session.add(Evaluation(id_passage=100, id_priorite=2))
    session.add(Evaluation(id_passage=101, id_priorite=1))
    session.add(Evaluation(id_passage=102, id_priorite=2))
    session.commit()

    assert count_by_priority(session) == {"P1": 1, "P2": 2, "P3": 0, "P4": 0}
def test_navigation_ecran_connu():
    nav = Navigator()
    nav.register("dashboard", "Tableau de bord")
    assert nav.show_screen("dashboard") == "Tableau de bord"
    assert nav.courant == "dashboard"


def test_navigation_ecran_inconnu():
    nav = Navigator()
    try:
        nav.show_screen("nimporte-quoi")
        assert False, "Une erreur était attendue"
    except ValueError:
        pass


def test_refresh_dashboard_base_vide():
    session = creer_session()
    resultat = refresh_dashboard(session)
    assert resultat["par_statut"]["EN_ATTENTE"] == 0
    assert resultat["par_priorite"] == {"P1": 0, "P2": 0, "P3": 0, "P4": 0}
    assert resultat["boxes"]["total"] == 0
    assert resultat["consultations"] == {"terminees": 0, "en_cours": 0}
    assert resultat["attente_moyenne"] is None


def test_couleur_priorite():
    assert couleur_priorite("P1") == "red"
    assert couleur_priorite("P4") == "green"
    assert couleur_priorite("P9") == "white"

def creer_passage(session, heure):
    passage = Passage(
        id_patient=1,
        motif="test",
        statut="TERMINE",
        date_arrivee=date(2026, 12, 2),
        heure_arrivee=heure,
    )
    session.add(passage)
    session.commit()
    session.refresh(passage)
    return passage


def creer_consultation(session, passage, numero_box, debut, fin=None):
    session.add(
        ConsultationEnregistree(
            id_passage=passage.id_passage,
            id_box=numero_box,
            date_consultation=debut.date(),
            heure_debut=debut,
            heure_fin=fin,
        )
    )
    session.commit()


def test_consultations_aucune():
    session = creer_session()
    assert consultations_summary(session) == {"terminees": 0, "en_cours": 0}


def test_consultations_terminees_et_en_cours():
    session = creer_session()
    p1 = creer_passage(session, time(10, 0))
    p2 = creer_passage(session, time(10, 0))
    p3 = creer_passage(session, time(10, 0))
    creer_consultation(session, p1, 1, datetime(2026, 12, 2, 10, 10), datetime(2026, 12, 2, 10, 40))
    creer_consultation(session, p2, 2, datetime(2026, 12, 2, 10, 20), datetime(2026, 12, 2, 10, 50))
    creer_consultation(session, p3, 3, datetime(2026, 12, 2, 11, 0))

    assert consultations_summary(session) == {"terminees": 2 ,"en_cours": 1}


def test_attente_moyenne_aucune():
    session = creer_session()
    assert average_wait_time(session) is None


def test_attente_moyenne():
    session = creer_session()
    p1 = creer_passage(session, time(10, 0))
    p2 = creer_passage(session, time(10, 0))
    creer_consultation(session, p1, 1, datetime(2026, 12, 2, 10, 10))
    creer_consultation(session, p2, 2, datetime(2026, 12, 2, 10, 30))

    assert average_wait_time(session) == 20.0


def test_texte_dashboard_base_vide():
    session = creer_session()
    donnees = refresh_dashboard(session)
    assert texte_dashboard(donnees) == "Aucun patient enregistré pour l'instant."


def test_couleur_tk():
    assert couleur_tk("P1") == "#D32F2F"
    assert couleur_tk("P9") == "#9E9E9E"

def test_duree_lisible():
    assert duree_lisible(None) == "aucune donnée"
    assert duree_lisible(45) == "45 min"
    assert duree_lisible(125) == "2 h 05"
    assert duree_lisible(8950) == "6 j 5 h"
