import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from sqlmodel import Session

from database.database import engine
from models.Passage import Passage


def afficher_historique_passages(parent, id_patient):

    # Récupérer les passages du patient
    with Session(engine) as session:
        passages = Passage.historique_patient(session, id_patient)

        historique = [
            {
                "id": p.id_passage,
                "date": p.date_arrivee,
                "heure": p.heure_arrivee,
                "motif": p.motif,
                "statut": p.statut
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
        ("N° Passage", 90),
        ("Date", 110),
        ("Heure", 100),
        ("Motif", 200),
        ("Statut", 150),
        ("Action", 120)
    ]

    for i, (nom, largeur) in enumerate(colonnes):
        tableau.grid_columnconfigure(i, minsize=largeur, weight=1)

    # En-tête
    entete = tk.Frame(tableau, bg="#DCE6F1")
    entete.grid(row=0, column=0, columnspan=6, sticky="ew")

    for i, (nom, largeur) in enumerate(colonnes):
        entete.grid_columnconfigure(i, minsize=largeur, weight=1)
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
        ligne.grid(row=numero, column=0, columnspan=6, sticky="ew", pady=4)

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

        ctk.CTkButton(
            ligne,
            text="Consulter",
            width=100,
            height=32,
            fg_color="#DCEEFF",
            hover_color="#C5E2F8",
            text_color="#09245B",
            font=("Arial", 11),
            command=lambda id=passage["id"]: consulter_passage(id)
        ).grid(row=0, column=5, padx=5, pady=5)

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
                Passage(
                    id_patient=id_patient,
                    motif=motif
                ).ajouter_passage(session)

        except ValueError as erreur:
            messagebox.showerror("Erreur", str(erreur))
            return

        messagebox.showinfo("Succès", "Le passage a été enregistré avec succès.")
        retour_fiche()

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