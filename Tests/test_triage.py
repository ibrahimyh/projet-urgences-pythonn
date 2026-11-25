from services.triage import calcul_score,charger_question,attribuer_priorite, evaluer
import json
from models.questionnaire import Question


# test de chargement de question json=>python
if __name__ == "__main__":
    questions = charger_question()
    print(len(questions))          # doit afficher 13
    print(questions[0].libelle)

# test de la calcule score
from services.triage import calcul_score, charger_question

if __name__ == "__main__":

    questions = charger_question()

    reponses = {
        1: "Oui",
        2: "Normale",
        3: "Aucun",
        4: "Non",
        5: "Aucun",
        6: "Non",
        7: "Faible",
        8: "Non",
        9: "Non",
        10: "Non",
        11: "Non",
        12: "Non",
        13: "Non"
    }

    score = calcul_score(questions, reponses)

    print("Score obtenu :", score)

if __name__ == "__main__":

    # test d'attribution des priorités
     print(attribuer_priorite(16))
     print(attribuer_priorite(12))
     print(attribuer_priorite(7))
     print(attribuer_priorite(3))
    #  print(attribuer_priorite(-1))

if __name__=="__main__":
    evaluation = evaluer(questions, reponses)

    print("Évaluation du patient :", evaluation)
    print("Score :", evaluation["score"])
    print("Priorité :", evaluation["priorite"])