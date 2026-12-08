import json
from pathlib import Path
from imene.models.questionnaire import Question
from imene.repositories.reponse import ReponseDB
from imene.repositories.triage_repo import enregistrer_evaluation


SEUIL_ARRET = 15 

#lire le fichier de json qui contient des question
def charger_question(chemin=None):
    if chemin is None:
        chemin = Path(__file__).resolve().parents[1] / "data" / "questions.json"
    # utf-8 pour pouvoir lire les caractères accentués
    # avec with le fichier se ferme automatiquement
    with open(chemin,encoding="utf-8") as f:

        # lit le fichier JSON et convertit son contenu en objet python 
        data = json.load(f)
        

    # on recupere le id_questionnaire dans questionnaire 
    # id_questionnaire=1 toujours
    id_questionnaire = data["questionnaire"]["id_questionnaire"]
    question = [] # une liste qui contient tout les question et leur choix
    for q in data["questions"]:
        question.append(Question(
            id_question=q["id_question"],
            id_questionnaire=id_questionnaire,
            libelle=q["libelle"],
            ordre_dans_questionnaire=q["ordre"],
            obligatoire=q["obligatoire"],
            choix=q["choix"],
        ))
        # trier les question selon ordre_dans_questionnaire
    return sorted(question,key=lambda q:q.ordre_dans_questionnaire)

    
def calcul_score(questions,reponses):
    score=0
    for q in questions:
        # récupérer la réponse
        reponse=reponses.get(q.id_question)

        if not q.verifier_reponses(reponse): #verifier que la réponse à la question obligatoire est valide
            raise ValueError(
                f"Question {q.id_question} : réponse manquante ou invalide" 
            )
        if reponse is None or str(reponse).strip()=="":
            continue # ignorer une question facultative sans reponse
        # ajouter les points de la reponse au score
        score = score + q.point_pour(reponse)
        if score >= SEUIL_ARRET:
            break
    return score


# attribuer priorité elle sert a recevoir un score puis elle applique les conditions pour trouver la priorite
def attribuer_priorite(score):
   if score <0:
        raise ValueError("le score ne peut pas être négative ")
   elif score>=15:
         return ("P1")
   elif score>=10:
        return("P2")
   elif score>=5:
         return("P3")
   else:
        return("P4")



# sert a ressembler le score et la priorité ensemble dans un dictionnaire
def evaluer(questions,reponses):
    score=calcul_score(questions,reponses)
    priorite = attribuer_priorite(score)
    evaluation = {"score": score, "priorite": priorite}
    return evaluation
        

def passer_evaluation(id_passage, questions, reponses):
    """reponses = {id_question: choix}. Calcule le score, puis enregistre dans la base."""
    # resultat renvoi le score et la priorité
    resultat = evaluer(questions, reponses)       # {"score": ..., "priorite": "P2"}

    objets = [] # il va contenir les réponses sous forme d'objets ReponseDB
    total = 0
    for q in questions:
        choix = reponses.get(q.id_question)
        if choix is None or str(choix).strip() == "":
            continue
        points = q.point_pour(choix)
        objets.append(ReponseDB(id_evaluation=0, id_question=q.id_question,
                                libelle_reponse=choix, points=points))
        total += points
        if total >= SEUIL_ARRET:      
            break

    id_evaluation = enregistrer_evaluation(
        id_passage, resultat["score"], resultat["priorite"], objets
    )
    return {**resultat, "id_evaluation": id_evaluation}
