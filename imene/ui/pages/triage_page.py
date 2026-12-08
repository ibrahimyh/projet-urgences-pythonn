import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from sqlalchemy.exc import SQLAlchemyError

from imene.services.triage import charger_question, passer_evaluation, SEUIL_ARRET

COULEURS = {"P1": "#D32F2F", "P2": "#F57C00", "P3": "#F9A825", "P4": "#388E3C"}
TEXTES = {
    "P1": "Urgence vitale",
    "P2": "Très urgent",
    "P3": "Urgent",
    "P4": "Non urgent",
}

  # Affiche le questionnaire dans la zone "parent" pour le passage id_passage.
  # "retour" est la fonction appelée à la fin (ou si on annule) pour revenir à la fiche.
def afficher_page_triage(parent, id_passage, retour):

    # Supprimer les anciens widgets de la page
    for widget in parent.winfo_children():
        widget.destroy()

    questions = charger_question()

     # Stocker la position actuelle et les réponses déjà données
    etat = {"index": 0, "reponses": {}}
    var_choix = tk.StringVar(value="")

    page = tk.Frame(parent, bg="#F1F4F9")
    page.pack(fill="both", expand=True)

    tk.Label(
        page, text="Questionnaire de triage",
        font=("Arial", 20, "bold"), bg="#F1F4F9", fg="#09245B"
    ).pack(anchor="w", padx=40, pady=(25, 10))

    carte = ctk.CTkFrame(
        page, fg_color="white", corner_radius=18,
        border_width=1, border_color="#E2E8F0"
    )
    carte.pack(fill="x", padx=40, pady=10)

    label_progression = ctk.CTkLabel(
        carte, text="", font=("Arial", 13), text_color="#8A94A6"
    )
    label_progression.pack(anchor="w", padx=30, pady=(25, 5))

    label_question = ctk.CTkLabel(
        carte, text="", font=("Arial", 20, "bold"),
        text_color="#09245B", wraplength=600, justify="left"
    )
    label_question.pack(anchor="w", padx=30, pady=(0, 15))

    zone_choix = tk.Frame(carte, bg="white")
    zone_choix.pack(anchor="w", padx=30, pady=(0, 15))

    zone_boutons = tk.Frame(carte, bg="white")
    zone_boutons.pack(fill="x", padx=30, pady=(0, 25))

    bouton_precedent = ctk.CTkButton(
        zone_boutons, text="← Précédent", height=45, width=160,
        corner_radius=12, fg_color="#EDF0F4", hover_color="#DCE3EB",
        text_color="#09245B", text_color_disabled="#B0B8C4",
        font=("Arial", 13, "bold")
    )
    bouton_precedent.pack(side="left")

    def annuler():
            if messagebox.askyesno(
                "Annuler le triage",
                "Abandonner le questionnaire ? Aucune évaluation ne sera enregistrée."
            ):
                retour()

    bouton_annuler = ctk.CTkButton(
        zone_boutons, text="Annuler", height=45, width=120,
        corner_radius=12, fg_color="#FCE4E4", hover_color="#F7CCCC",
        text_color="#C62828", font=("Arial", 13),
        command=annuler
    )
    bouton_annuler.pack(side="left", padx=10)

    bouton_suivant = ctk.CTkButton(
        zone_boutons, text="Suivant", height=45, width=160,
        corner_radius=12, fg_color="#09245B", hover_color="#06417C",
        font=("Arial", 13, "bold")
    )
    bouton_suivant.pack(side="right")

    def score_jusqu_ici():
        total = 0

        # Calculer le score des réponses données jusqu'à la question actuelle
        for q in questions[:etat["index"] + 1]:
            choix = etat["reponses"].get(q.id_question)
            if choix:
                total += q.point_pour(choix)
        return total

    def afficher_question():
        # Récupérer la question correspondant à l'index actuel
        question = questions[etat["index"]]
        derniere = etat["index"] == len(questions) - 1

        # Restaurer la réponse déjà sélectionnée si elle existe
        var_choix.set(etat["reponses"].get(question.id_question, ""))

         # Mettre à jour la progression et le texte de la question
        label_progression.configure(
            text=f"Question {etat['index'] + 1} / {len(questions)}"
        )
        label_question.configure(text=question.libelle)

        for widget in zone_choix.winfo_children():
            widget.destroy()

         # Afficher les choix possibles sous forme de boutons radio   
        for texte in question.choix:
            ctk.CTkRadioButton(
                zone_choix, text=texte, value=texte, variable=var_choix,
                font=("Arial", 15), text_color="#26364A"
            ).pack(anchor="w", pady=8)

        # Désactiver le bouton précédent sur la première question
        bouton_precedent.configure(
            state="disabled" if etat["index"] == 0 else "normal"
        )

        # Adapter le texte du bouton selon la position dans le questionnaire
        bouton_suivant.configure(text="Terminer" if derniere else "Suivant")

    def precedent():
        if etat["index"] == 0:
            return
        
        question = questions[etat["index"]]
        choix = var_choix.get()

         # Sauvegarder la réponse avant de revenir à la question précédente
        if choix:
            etat["reponses"][question.id_question] = choix

        etat["index"] -= 1
        afficher_question()

    def suivant():
        question = questions[etat["index"]]
        choix = var_choix.get()

        if not choix:
            messagebox.showwarning("Réponse manquante", "Choisis une réponse.")
            return

        etat["reponses"][question.id_question] = choix

        derniere = etat["index"] == len(questions) - 1

        # Terminer si le seuil d'arrêt est atteint ou si c'est la dernière question
        if score_jusqu_ici() >= SEUIL_ARRET or derniere:
            terminer()
        else:
            etat["index"] += 1
            afficher_question()

    def terminer():
         # On n'envoie que les réponses jusqu'à la question actuelle : si l'utilisateur
         # est revenu en arrière puis s'est arrêté plus tot  les anciennes réponses
         # situées plus loin ne doivent pas être enregistrées

        reponses_finales = {
            q.id_question: etat["reponses"][q.id_question]
            for q in questions[:etat["index"] + 1]
            if q.id_question in etat["reponses"]
        }

        try:
            resultat = passer_evaluation(id_passage, questions, reponses_finales)
        except ValueError as erreur:
            messagebox.showwarning("Questionnaire", str(erreur))
            return
        except SQLAlchemyError:
            messagebox.showerror("Erreur", "L'évaluation n'a pas pu être enregistrée.")
            return
        niveau = resultat["priorite"]

        for widget in carte.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            carte, text=niveau, font=("Arial", 48, "bold"),
            text_color="white", fg_color=COULEURS[niveau],
            corner_radius=15, width=160, height=90
        ).pack(pady=(30, 10))

        ctk.CTkLabel(
            carte, text=TEXTES[niveau], font=("Arial", 20, "bold"),
            text_color="#09245B"
        ).pack()

        ctk.CTkLabel(
            carte, text=f"Score : {resultat['score']}",
            font=("Arial", 14), text_color="#8A94A6"
        ).pack(pady=(5, 20))

        ctk.CTkButton(
            carte, text="Terminer", height=42, width=160,
            fg_color="#09245B", hover_color="#06417C",
            command=retour
        ).pack(pady=(0, 30))

    bouton_precedent.configure(command=precedent)
    bouton_suivant.configure(command=suivant)

    afficher_question()
