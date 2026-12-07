
import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session

from dihia.database.database import engine
from dihia.models.patient import Patient


def afficher_formulaire_ajout(parent, retour_liste):

    # Supprimer les éléments de la page actuelle
    for widget in parent.winfo_children():
        widget.destroy()

    # Conteneur principal
    formulaire_frame = tk.Frame(parent, bg="#F1F4F9")
    formulaire_frame.pack(fill="both", expand=True)

    # Titre
    titre = tk.Label(
        formulaire_frame,
        text="Nouveau Dossier Patient",
        font=("Arial", 20, "bold"),
        bg="#F1F4F9",
        fg="#002B5B"
    )
    titre.pack(anchor="w", padx=40, pady=(20, 5))

    # Bouton retour
    retour = ctk.CTkButton(
        formulaire_frame,
        text="← Retour à la liste",
        height=38,
        width=160,
        corner_radius=10,
        fg_color="transparent",
        hover_color="#DCE9F4",
        text_color="#002B5B",
        font=("Arial", 12),
        command=retour_liste
    )
    retour.pack(anchor="w", padx=35, pady=(5, 15))

    # Carte principale
    carte = ctk.CTkFrame(
        formulaire_frame,
        fg_color="#FFFFFF",
        corner_radius=18,
        border_width=1,
        border_color="#E2E8F0"
    )
    carte.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=(0, 25)
    )

    # Conteneur des champs
    champs_frame = ctk.CTkFrame(
        carte,
        fg_color="transparent"
    )
    champs_frame.pack(
        fill="x",
        padx=30,
        pady=25
    )

    # Deux colonnes de même largeur
    champs_frame.grid_columnconfigure(0, weight=1)
    champs_frame.grid_columnconfigure(1, weight=1)

    # Section identité
    titre_identite = ctk.CTkLabel(
        champs_frame,
        text="IDENTITÉ",
        font=("Arial", 16, "bold"),
        text_color="#3CB5EC"
    )
    titre_identite.grid(
        row=0, column=0,
        columnspan=2,
        sticky="w",
        pady=(0, 15)
    )

    # Prénom
    label_prenom = ctk.CTkLabel(
        champs_frame,
        text="Prénom *",
        text_color="#002B5B"
    )
    label_prenom.grid(row=1, column=0, sticky="w", padx=(0, 10))

    champ_prenom = ctk.CTkEntry(
        champs_frame,
        placeholder_text="Ex : Dihia",
        height=42,
        corner_radius=10,
        border_width=1,
        border_color="#DCE3EB",
        fg_color="white",
        text_color="#002B5B",
        placeholder_text_color="#929EAC",
        font=("Arial", 14)
    )
    champ_prenom.grid(
        row=2, column=0,
        sticky="ew",
        padx=(0, 10),
        pady=(5, 20)
    )

    # Nom
    label_nom = ctk.CTkLabel(
        champs_frame,
        text="Nom *",
        text_color="#002B5B"
    )
    label_nom.grid(row=1, column=1, sticky="w", padx=(10, 0))

    champ_nom = ctk.CTkEntry(
        champs_frame,
        placeholder_text="Ex : BENMOUSSA",
        height=42,
        corner_radius=10,
        border_width=1,
        border_color="#DCE3EB",
        fg_color="white",
        text_color="#002B5B",
        placeholder_text_color="#929EAC",
        font=("Arial", 14)
    )
    champ_nom.grid(
        row=2, column=1,
        sticky="ew",
        padx=(10, 0),
        pady=(5, 20)
    )

    # Section contact
    titre_contact = ctk.CTkLabel(
        champs_frame,
        text="CONTACT ET LOCALISATION",
        font=("Arial", 16, "bold"),
        text_color="#3CB5EC"
    )
    titre_contact.grid(
        row=3, column=0,
        columnspan=2,
        sticky="w",
        pady=(5, 15)
    )

    # Téléphone
    label_tel = ctk.CTkLabel(
        champs_frame,
        text="N° Téléphone *",
        text_color="#002B5B"
    )
    label_tel.grid(row=4, column=0, sticky="w", padx=(0, 10))

    champ_tel = ctk.CTkEntry(
        champs_frame,
        placeholder_text="Ex : 0626522154",
        height=42,
        corner_radius=10,
        border_width=1,
        border_color="#DCE3EB",
        fg_color="white",
        text_color="#002B5B",
        placeholder_text_color="#929EAC",
        font=("Arial", 14)
    )
    champ_tel.grid(
        row=5, column=0,
        sticky="ew",
        padx=(0, 10),
        pady=(5, 20)
    )

    # Adresse
    label_adresse = ctk.CTkLabel(
        champs_frame,
        text="Adresse *",
        text_color="#002B5B"
    )
    label_adresse.grid(row=4, column=1, sticky="w", padx=(10, 0))

    champ_adresse = ctk.CTkEntry(
        champs_frame,
        placeholder_text="Ex : Évry",
        height=42,
        corner_radius=10,
        border_width=1,
        border_color="#DCE3EB",
        fg_color="white",
        text_color="#002B5B",
        placeholder_text_color="#929EAC",
        font=("Arial", 14)
    )
    champ_adresse.grid(
        row=5, column=1,
        sticky="ew",
        padx=(10, 0),
        pady=(5, 20)
    )

    # Zone des boutons
    boutons_frame = ctk.CTkFrame(
        carte,
        fg_color="transparent"
    )
    boutons_frame.pack(
        fill="x",
        padx=30,
        pady=(10, 25)
    )

    # Bouton Annuler
    bouton_annuler = ctk.CTkButton(
        boutons_frame,
        text="Annuler",
        height=45,
        width=145,
        corner_radius=12,
        fg_color="#E2EAF2",
        hover_color="#CFDCE9",
        text_color="#002B5B",
        font=("Arial", 13, "bold"),
        command=retour_liste
    )
    bouton_annuler.pack(side="right", padx=8)

    # Bouton Créer le patient
    def creer_patient():

        # Récupérer les valeurs des champs
        prenom = champ_prenom.get().strip()
        nom = champ_nom.get().strip()
        telephone = champ_tel.get().strip()
        adresse = champ_adresse.get().strip()

        # Vérifier que les champs sont remplis
        if not prenom or not nom or not telephone or not adresse:
            messagebox.showwarning(
                "Champs obligatoires",
                "Veuillez remplir tous les champs."
            )
            return

        try:
           
            patient = Patient(
                nom=nom,
                prenom=prenom,
                num_tel=telephone,
                adresse=adresse
            )

            # Enregistrer le patient dans la base de données
            with Session(engine) as session:
                patient.ajouter_patient(session)

            messagebox.showinfo(
                "Succès",
                "Le patient a été ajouté avec succès."
            )

            # Revenir à la liste et actualiser le tableau
            retour_liste()

        except ValueError as erreur:
            messagebox.showerror("Erreur de saisie", str(erreur))

        except SQLAlchemyError as erreur:
            messagebox.showerror(
            "Erreur de base de données",
            f"Impossible d'enregistrer le patient : {erreur}"
    )
    bouton_creer = ctk.CTkButton(
        boutons_frame,
        text="Créer le patient",
        height=45,
        width=180,
        corner_radius=12,
        fg_color="#002B5B",
        hover_color="#06417C",
        text_color="white",
        font=("Arial", 13, "bold"),
         command=creer_patient
    )
    bouton_creer.pack(side="right", padx=5)
