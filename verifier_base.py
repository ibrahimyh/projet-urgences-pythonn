from repositories.triage_repo import historique_passage

for ev in historique_passage(1):
    print("Evaluation", ev["id_evaluation"], "| score", ev["score"],
          "| priorité", ev["id_priorite"])
    for id_question, reponse, points in ev["reponses"]:
        print("   question", id_question, ":", reponse, "->", points, "pts")