from sqlmodel import Session,select
from datetime import datetime, timezone
from imene.repositories.evaluation import Evaluation
from dihia.database.database import engine
from imene.repositories.reponse import ReponseDB
from dihia.models.patient import Patient
from dihia.models.Passage import Passage

NUMERO = {"P1": 1, "P2": 2, "P3": 3, "P4": 4}


def enregistrer_evaluation(id_passage, score, niveau, reponses): #c les donnee que l'utilisateur insére
    """ reponses = liste d'objets ReponseDB """
    with Session(engine) as session:
        passage = session.get(Passage, id_passage)
        if passage is None:
            raise ValueError("Ce passage n'existe pas.")
        if passage.statut != "EN_ATTENTE":
            raise ValueError("Ce passage n'est plus en attente.")
        evaluation = Evaluation(
            id_passage=id_passage,
            id_priorite=NUMERO[niveau],
            date_evaluation = datetime.now(timezone.utc),
            score=score,
        )
        session.add(evaluation)
        session.flush()
        id_evaluation=evaluation.id_evaluation


        for reponse in reponses:
            reponse.id_evaluation=id_evaluation
            session.add(reponse)


        session.commit()
        return id_evaluation

# if __name__== "__main__" :
#     reponses = [
#     ReponseDB(id_evaluation=0, id_question=1, libelle_reponse="Oui", points=0),
#     ReponseDB(id_evaluation=0, id_question=2, libelle_reponse="Difficile", points=10),
    
#     ]
#     reponses2= [
#         ReponseDB(id_evaluation=0, id_question=1, libelle_reponse="Oui", points=0),
#         ReponseDB(id_evaluation=0, id_question=2, libelle_reponse="Difficile", points=10),
#     ]


#     numero = enregistrer_evaluation(
#         id_passage=1,
#         score=10,
#         niveau="P2",
#         reponses=reponses,
#     )
#     numero = enregistrer_evaluation(
#             id_passage=1,
#             score=10,
#             niveau="P2",
#             reponses=reponses2,
#         )


#     print("Évaluation enregistrée, numéro :", numero)



def lire_historique_patient(nom_patient):

    with Session(engine) as session:

       #  1 .Rechercher les patients par leur noms
      patients = Patient.rechercher(session,nom_patient)

      historique = []

      #2 .Parcourir les patients trouvés
      for patient in patients:    
           #3. Récuperer tout leurs passage
           passages = Passage.historique_patient(
               session, patient.id_patient
            
            )

           for passage in passages:
               # 4.Récupérer les évaluation de chaque passage
               evaluations = session.exec(
                   select(Evaluation).where(Evaluation.id_passage == passage.id_passage)
                   .order_by(Evaluation.date_evaluation.desc())
               ).all()


               for evaluation in evaluations:

                   #5.Récupérer les réponses de chaque évaluation
                   reponses = session.exec(select(ReponseDB).where (ReponseDB.id_evaluation == evaluation.id_evaluation)
                                           
                   ).all()


                   historique.append({
                       "patient": patient,
                       "passage":passage,
                       "evaluation":evaluation,
                       "reponses": reponses

                   })
    return historique      



def historique_passage(id_passage):
    """Évaluations d'un passage (la plus récente d'abord), avec leurs réponses."""
    with Session(engine) as session:
        requete = (select(Evaluation)
                   .where(Evaluation.id_passage == id_passage)
                   .order_by(Evaluation.date_evaluation.desc()))
        historique = []
        for ev in session.exec(requete).all():
            reps = session.exec(
                select(ReponseDB).where(ReponseDB.id_evaluation == ev.id_evaluation)
            ).all()
            historique.append({
                "id_evaluation": ev.id_evaluation,
                "date": ev.date_evaluation,
                "score": ev.score,
                "id_priorite": ev.id_priorite,
                "reponses": [(r.id_question, r.libelle_reponse, r.points) for r in reps],
            })
        return historique


def reponses_evaluation(id_evaluation):
    with Session(engine) as session:
        requete = (select(ReponseDB)
                   .where(ReponseDB.id_evaluation == id_evaluation)
                   .order_by(ReponseDB.id_question))
        return session.exec(requete).all()


# une fonction qui supprime evaluation
def supprimer_evaluation(id_evaluation):
    with Session(engine) as session:
        evaluation = session.get(Evaluation, id_evaluation)
        if evaluation is None:
            return False

        reponses = session.exec(
            select(ReponseDB).where(ReponseDB.id_evaluation == id_evaluation)
        ).all()
        for reponse in reponses:
            session.delete(reponse)

        session.flush()
        session.delete(evaluation)
        session.commit()
        return True
