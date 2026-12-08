import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from sqlmodel import Session, select

from dihia.database.database import engine
from dihia.models.Passage import Passage
from imene.repositories.evaluation import Evaluation
from imene.repositories.reponse import ReponseDB
from imene.repositories.triage_repo import supprimer_evaluation
from imene.services.triage import charger_question

COULEURS = {"P1": "#D32F2F", "P2": "#F57C00", "P3": "#F9A825", "P4": "#388E3C"}


def afficher_evaluations_patient(parent, id_patient, retour_fiche=None):

    with Session(engine) as session:
        passages = Passage.historique_patient(session, id_patient)

        # recuperer les identifiant de tous les passagers
        ids_passages = [p.id_passage for p in passages]

        evaluations = []
        if ids_passages:
            lignes = session.exec(
                select(Evaluation)
                .where(Evaluation.id_passage.in_(ids_passages))
                .order_by(Evaluation.date_evaluation.desc())
            ).all()
            evaluations = [
                {
                    "id": e.id_evaluation,
                    "passage": e.id_passage,
                    "date": e.date_evaluation,
                    "score": e.score,
                    "niveau": f"P{e.id_priorite}",
                }
                for e in lignes
            ]


    # supprimer les anciens widgets avant d'afficher le contenu
    for widget in parent.winfo_children():
        widget.destroy()

    # vérifier si le patient posséde des evaluations
    if not evaluations:
        ctk.CTkLabel(
            parent,
            text="Aucune évaluation pour ce patient.",
            text_color="#8A94A6",
            font=("Arial", 14)
        ).pack(pady=30)
        return
    
    # creer une zone défilante pour afficher les evaluations
    tableau = ctk.CTkScrollableFrame(parent, fg_color="white", corner_radius=12)
    tableau.pack(fill="both", expand=True, padx=10, pady=10)

    colonnes = [
        ("N° Évaluation", 100),
        ("Date", 150),
        ("N° Passage", 100),
        ("Score", 70),
        ("Priorité", 90),
        ("Action", 250),
    ]
    nb_colonnes = len(colonnes)

    for i, (nom, largeur) in enumerate(colonnes):
        tableau.grid_columnconfigure(i, weight=largeur, uniform="col")

    # creer l'en-tête du tableau
    entete = tk.Frame(tableau, bg="#DCE6F1")
    entete.grid(row=0, column=0, columnspan=nb_colonnes, sticky="ew")

    for i, (nom, largeur) in enumerate(colonnes):
        entete.grid_columnconfigure(i, weight=largeur, uniform="col")
        tk.Label(
            entete, text=nom, bg="#DCE6F1", fg="#09245B",
            font=("Arial", 12, "bold"), pady=12
        ).grid(row=0, column=i, sticky="ew", padx=3)

    # fonction permettant de consulter les reponses d'une evaluation
    def voir_details(id_evaluation):

        libelles = {q.id_question: q.libelle for q in charger_question()}

        # Récupérer les réponses enregistrées pour cette évaluation
        with Session(engine) as session:
            reponses = session.exec(
                select(ReponseDB)
                .where(ReponseDB.id_evaluation == id_evaluation)
                .order_by(ReponseDB.id_question)
            ).all()

            # Préparer les réponses sous forme de lignes de texte
            lignes = [
                f"{libelles.get(r.id_question, r.id_question)} : "
                f"{r.libelle_reponse} ({r.points} pts)"
                for r in reponses
            ]

        messagebox.showinfo(
            f"Évaluation n° {id_evaluation}",
            "\n".join(lignes) if lignes else "Aucune réponse enregistrée."
        )

    def supprimer(id_evaluation):
        confirmation = messagebox.askyesno(
            "Supprimer l'évaluation",
            f"Supprimer définitivement l'évaluation n° {id_evaluation} "
            "et ses réponses ?"
        )
        if not confirmation:
            return

        supprimer_evaluation(id_evaluation)

        if retour_fiche:
            retour_fiche()
        else:
            afficher_evaluations_patient(parent, id_patient)

    for numero, ev in enumerate(evaluations, start=1):

        ligne = tk.Frame(tableau, bg="white")
        ligne.grid(row=numero, column=0, columnspan=nb_colonnes,
                   sticky="ew", pady=4)

        for i, (nom, largeur) in enumerate(colonnes):
            ligne.grid_columnconfigure(i, weight=largeur, uniform="col")

        valeurs = [
            ev["id"],
            ev["date"].strftime("%d/%m/%Y %H:%M"),
            ev["passage"],
            ev["score"],
        ]

        for i, valeur in enumerate(valeurs):
            tk.Label(
                ligne, text=valeur, bg="white", fg="#26364A",
                font=("Arial", 11), pady=12
            ).grid(row=0, column=i, sticky="nsew", padx=3)

        tk.Label(
            ligne, text=ev["niveau"], bg=COULEURS[ev["niveau"]], fg="white",
            font=("Arial", 12, "bold"), width=5, pady=6
        ).grid(row=0, column=4, padx=3)

        actions = tk.Frame(ligne, bg="white")
        actions.grid(row=0, column=5, padx=5, pady=5)

        ctk.CTkButton(
            actions, text="Détails", width=90, height=32,
            fg_color="#DCEEFF", hover_color="#C5E2F8",
            text_color="#09245B", font=("Arial", 11),
            command=lambda id=ev["id"]: voir_details(id)
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            actions, text="Supprimer", width=90, height=32,
            fg_color="#FCE4E4", hover_color="#F7CCCC",
            text_color="#C62828", font=("Arial", 11),
            command=lambda id=ev["id"]: supprimer(id)
        ).pack(side="left", padx=3)