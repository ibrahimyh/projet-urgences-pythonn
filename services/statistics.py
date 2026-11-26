from sqlmodel import func, select

from models.box import Box
from models.evaluation import Evaluation
from models.Passage import STATUTS, Passage
from models.priorite import Priorite

NIVEAUX = ("P1", "P2", "P3", "P4")


def count_by_status(session):
    resultat = {s: 0 for s in STATUTS}
    requete = select(Passage.statut, func.count()).group_by(Passage.statut)
    for statut, nombre in session.exec(requete).all():
        if statut in resultat:
            resultat[statut] = nombre
    return resultat


def box_occupancy(session):
    total = session.exec(select(func.count()).select_from(Box)).one()
    occupes = session.exec(
        select(func.count()).select_from(Box).where(Box.libre == False)  # noqa: E712
    ).one()
    libres = total - occupes
    taux = occupes / total if total else 0.0
    return {"total": total, "occupes": occupes, "libres": libres, "taux": taux}


def count_by_priority(session):
    resultat = {n: 0 for n in NIVEAUX}
    requete = (
        select(Priorite.niveau, func.count())
        .select_from(Evaluation)
        .join(Priorite, Priorite.id_priorite == Evaluation.id_priorite)
        .group_by(Priorite.niveau)
    )
    for niveau, nombre in session.exec(requete).all():
        if niveau in resultat:
            resultat[niveau] = nombre
    return resultat


def refresh_dashboard(session):
    return {
        "par_statut": count_by_status(session),
        "par_priorite": count_by_priority(session),
        "boxes": box_occupancy(session),
    }