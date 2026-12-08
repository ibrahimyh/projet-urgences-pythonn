from datetime import datetime
from sqlmodel import func, select

from ibrahim.box import Box
from imene.repositories.evaluation import Evaluation
from dihia.models.Passage import STATUTS, Passage
from imene.repositories.priorite import PrioriteDB as Priorite
from ibrahim.consultation_enregistree import ConsultationEnregistree
# niveayx de priorite possibles(P1 = le plus urgent)
NIVEAUX = ("P1", "P2", "P3", "P4")


# nombre de passages par statut
def count_by_status(session):
     # on met tous les statuts a 0 pour qu'ils apparaissent meme s'il n'y a aucun passage
    resultat = {s: 0 for s in STATUTS}
    requete = select(Passage.statut, func.count()).group_by(Passage.statut)
    for statut, nombre in session.exec(requete).all():
        if statut in resultat:
            resultat[statut] = nombre
    return resultat

# occupation des box (total, occupes, libres, taux)
def box_occupancy(session):
    total = session.exec(select(func.count()).select_from(Box)).one()
    occupes = session.exec(
        select(func.count()).select_from(Box).where(Box.libre == False)  # noqa: E712
    ).one()
    libres = total - occupes
     # on evite la division par 0 si aucun box
    taux = occupes / total if total else 0.0
    return {"total": total, "occupes": occupes, "libres": libres, "taux": taux}

# nombre d'evaluations par niveau de priorite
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

# regroupe toutes les stats pour le tableau de bord
def refresh_dashboard(session):
    return {
        "par_statut": count_by_status(session),
        "par_priorite": count_by_priority(session),
        "boxes": box_occupancy(session),
        "consultations": consultations_summary(session),
        "attente_moyenne": average_wait_time(session),  
    }
# consultations terminees et en cour
def consultations_summary(session):
    # terminee = il y a une heure de fin
    terminees = session.exec(
        select(func.count())
        .select_from(ConsultationEnregistree)
        .where(ConsultationEnregistree.heure_fin.is_not(None))
    ).one()
    # en cours = commencee mais pas encore finie
    en_cours = session.exec(
        select(func.count())
        .select_from(ConsultationEnregistree)
        .where(
            ConsultationEnregistree.heure_debut.is_not(None),
            ConsultationEnregistree.heure_fin.is_(None),
        )
    ).one()
    return {"terminees": terminees, "en_cours": en_cours}
# temps d'attente moyen en minutes entre l'arrivee et le debut de la consultation
def average_wait_time(session):
    requete = (
        select(
            Passage.date_arrivee,
            Passage.heure_arrivee,
            ConsultationEnregistree.heure_debut,
        )
        .select_from(Passage)
        .join(
            ConsultationEnregistree,
            ConsultationEnregistree.id_passage == Passage.id_passage,
        )
        .where(ConsultationEnregistree.heure_debut.is_not(None))
    )
    attentes = []
    for jour, heure, debut in session.exec(requete).all():
        # on recombine la date et l'heure d'arrivee
        arrivee = datetime.combine(jour, heure)
        minutes = (debut - arrivee).total_seconds() / 60
        # on ignore les valeurs negative
        if minutes >= 0:
            attentes.append(minutes)
             # None si aucune consultation
    return sum(attentes) / len(attentes) if attentes else None
