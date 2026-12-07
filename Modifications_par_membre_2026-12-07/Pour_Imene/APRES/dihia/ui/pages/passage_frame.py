import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from sqlmodel import Session,select
from imene.ui.pages.triage_page import afficher_page_triage
from imene.repositories.evaluation import Evaluation
from dihia.database.database import engine
from dihia.models.Passage import Passage


COULEURS = {"P1": "#D32F2F", "P2": "#F57C00", "P3": "#F9A825", "P4": "#388E3C"}

def afficher_historique_passages(parent, id_patient,
                                 zone_principale=None, retour_fiche=None):

    # Récupérer les passages du patient et leur dernière priorité
    with Session(engine) as session:
        passages = Passage.historique_patient(session, id_patient)
        ids_passages = [p.id_passage for p in passages]

        priorites = {}
        if ids_passages:
            evaluations = session.exec(
                select(Evaluation)
                .where(Evaluation.id_passage.in_(ids_passages))
                .order_by(Evaluation.date_evaluation, Evaluation.id_evaluation)
            ).all()
            for e in evaluations:
                priorites[e.id_passage] = f"P{e.id_priorite}"

        historique = [
            {
                "id": p.id_passage,
                "date": p.date_arrivee,
                "heure": p.heure_arrivee,
                "motif": p.motif,
                "statut": p.statut,
                "priorite": priorites.get(p.id_passage)
            }
            for p in passages
        ]

    for widget in parent.winfo_children():
        widget.destroy()

    # Vérifier si le patient possède des passages
    if not historique:
        ctk.CTkLabel(
            parent,
            text="Aucun passage enregistré pour ce patient.",
            text_color="#8A94A6",
            font=("Arial", 14)
        ).pack(pady=30)
        return

    # Créer le tableau défilant
    tableau = ctk.CTkScrollableFrame(
        parent,
        fg_color="white",
        corner_radius=12
    )
    tableau.pack(fill="both", expand=True, padx=10, pady=10)

    # Définir les colonnes
    colonnes = [
        ("N° Passage", 70),
        ("Date", 110),
        ("Heure", 70),
        ("Motif", 150),
        ("Statut", 130),
        ("Priorité", 80),
        ("Action", 320)
    ]
    nb_colonnes = len(colonnes)

    for i, (nom, largeur) in enumerate(colonnes):
        tableau.grid_columnconfigure(i, weight=largeur, uniform="col")

    # En-tête
    entete = tk.Frame(tableau, bg="#DCE6F1")
    entete.grid(row=0, column=0, columnspan=nb_colonnes, sticky="ew")
    for i, (nom, largeur) in enumerate(colonnes):
        entete.grid_columnconfigure(i, weight=largeur, uniform="col")
        tk.Label(
            entete,
            text=nom,
            bg="#DCE6F1",
            fg="#09245B",
            font=("Arial", 12, "bold"),
            pady=12
        ).grid(row=0, column=i, sticky="ew", padx=3)

    # Consulter un passage en détail
    def consulter_passage(id_passage):

        with Session(engine) as session:
            passage = session.get(Passage, id_passage)

            if passage is None:
                messagebox.showerror("Erreur", "Passage introuvable.")
                return

            infos = {
                "id": passage.id_passage,
                "date": passage.date_arrivee,
                "heure": passage.heure_arrivee,
                "motif": passage.motif,
                "statut": passage.statut
            }

        messagebox.showinfo(
            "Détails du passage",
            f"Passage n° {infos['id']}\n"
            f"Date : {infos['date'].strftime('%d/%m/%Y')}\n"
            f"Heure : {infos['heure'].strftime('%H:%M')}\n"
            f"Motif : {infos['motif']}\n"
            f"Statut : {infos['statut']}"
        )

    # Afficher les passages
    for numero, passage in enumerate(historique, start=1):

        ligne = tk.Frame(tableau, bg="white")
        ligne.grid(row=numero, column=0, columnspan=nb_colonnes,
                   sticky="ew", pady=4)

        for i, (nom, largeur) in enumerate(colonnes):
            ligne.grid_columnconfigure(i, minsize=largeur, weight=1)

        informations = [
            passage["id"],
            passage["date"].strftime("%d/%m/%Y"),
            passage["heure"].strftime("%H:%M"),
            passage["motif"],
            passage["statut"]
        ]

        for i, valeur in enumerate(informations):
            tk.Label(
                ligne,
                text=valeur,
                bg="white",
                fg="#26364A",
                font=("Arial", 11),
                pady=12,
                wraplength=180
            ).grid(row=0, column=i, sticky="nsew", padx=3)

        # Colonne Priorité
        niveau = passage["priorite"]
        if niveau:
            tk.Label(
                ligne,
                text=niveau,
                bg=COULEURS[niveau],
                fg="white",
                font=("Arial", 12, "bold"),
                width=4,
                pady=6
            ).grid(row=0, column=5, padx=3)
        else:
            tk.Label(
                ligne,
                text="-",
                bg="white",
                fg="#8A94A6",
                font=("Arial", 12)
            ).grid(row=0, column=5, padx=3)

        # Colonne Action
        actions = tk.Frame(ligne, bg="white")
        actions.grid(row=0, column=6, padx=5, pady=5)

        ctk.CTkButton(
            actions,
            text="Consulter",
            width=85,
            height=32,
            fg_color="#DCEEFF",
            hover_color="#C5E2F8",
            text_color="#09245B",
            font=("Arial", 11),
            command=lambda id=passage["id"]: consulter_passage(id)
        ).pack(side="left", padx=3)

        if niveau is None and zone_principale is not None:
            ctk.CTkButton(
                actions,
                text="reprendre le questionnaire",
                width=105,
                height=32,
                fg_color="#D32F2F",
                hover_color="#B71C1C",
                text_color="white",
                font=("Arial", 11),
                command=lambda id=passage["id"]: afficher_page_triage(
                    zone_principale, id, retour_fiche
                )
            ).pack(side="left", padx=3)

"""fonction pour ajouter un passage """
def afficher_formulaire_passage(parent, id_patient, retour_fiche):

    for widget in parent.winfo_children():
        widget.destroy()

    page = tk.Frame(parent, bg="#F1F4F9")
    page.pack(fill="both", expand=True)

    ctk.CTkButton(
        page,
        text="← Retour à la fiche patient",
        width=190,
        fg_color="transparent",
        hover_color="#DCE6F1",
        text_color="#09245B",
        command=retour_fiche
    ).pack(anchor="w", padx=30, pady=20)

    ctk.CTkLabel(
        page,
        text="Nouveau passage aux urgences",
        font=("Arial", 23, "bold"),
        text_color="#09245B"
    ).pack(anchor="w", padx=30, pady=15)

    carte = ctk.CTkFrame(page, fg_color="white", corner_radius=18)
    carte.pack(fill="both", expand=True, padx=30, pady=10)

    ctk.CTkLabel(
        carte,
        text=f"Numéro du patient : {id_patient}",
        font=("Arial", 15, "bold"),
        text_color="#09245B"
    ).pack(anchor="w", padx=25, pady=(20, 10))

    ctk.CTkLabel(
        carte,
        text="Motif d'arrivée *",
        font=("Arial", 14, "bold"),
        text_color="#09245B"
    ).pack(anchor="w", padx=25, pady=(10, 5))

    champ_motif = ctk.CTkEntry(
        carte,
        placeholder_text="Exemple : douleurs abdominales",
        height=40,
        width=500
    )
    champ_motif.pack(anchor="w", padx=25)

    def enregistrer_passage():

        motif = champ_motif.get().strip()

        if not motif:
            messagebox.showwarning(
                "Champ obligatoire",
                "Veuillez saisir le motif d'arrivée."
            )
            return

        try:
            with Session(engine) as session:
                passage = Passage(
                    id_patient=id_patient,
                    motif=motif
                ).ajouter_passage(session)
                id_passage = passage.id_passage

        except ValueError as erreur:
            messagebox.showerror("Erreur", str(erreur))
            return

        afficher_page_triage(parent, id_passage, retour_fiche)

        # messagebox.showinfo("Succès", "Le passage a été enregistré avec succès.")
        # retour_fiche()

    boutons = ctk.CTkFrame(carte, fg_color="transparent")
    boutons.pack(anchor="e", padx=25, pady=25)

    ctk.CTkButton(
        boutons,
        text="Annuler",
        width=120,
        height=40,
        fg_color="#EDF0F4",
        hover_color="#DCE3EB",
        text_color="#09245B",
        command=retour_fiche
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        boutons,
        text="Enregistrer le passage",
        width=190,
        height=40,
        fg_color="#09245B",
        hover_color="#06417C",
        command=enregistrer_passage
    ).pack(side="left", padx=5)
