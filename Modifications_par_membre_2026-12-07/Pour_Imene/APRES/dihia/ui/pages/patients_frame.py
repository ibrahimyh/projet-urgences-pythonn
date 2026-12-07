
import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from sqlmodel import Session, select

from dihia.database.database import engine
from dihia.models.Passage import Passage
from dihia.models.patient import Patient
from dihia.ui.pages.ajouter_patient_frame import afficher_formulaire_ajout
from imene.ui.pages.evaluations_frame import afficher_evaluations_patient
from dihia.ui.pages.passage_frame import (
    afficher_formulaire_passage,
    afficher_historique_passages,
)


def afficher_page_patients(parent):

    # Supprimer les anciens éléments de la page
    for widget in parent.winfo_children():
        widget.destroy()

    patients_frame = tk.Frame(parent, bg="#F1F4F9")
    patients_frame.pack(fill="both", expand=True)

    # Titre
    titre = tk.Label(
        patients_frame,
        text="Gestion des patients",
        bg="#F1F4F9",
        fg="#09245B",
        font=("Arial", 23, "bold")
    )
    titre.pack(anchor="w", padx=30, pady=25)

    # Zone de recherche et bouton d'ajout
    actions_frame = tk.Frame(patients_frame, bg="#F1F4F9")
    actions_frame.pack(fill="x", padx=30, pady=10)

    recherche = ctk.CTkEntry(
        actions_frame,
        placeholder_text="Rechercher un patient...",
        height=42,
        corner_radius=10,
        font=("Arial", 14),
        border_color="#DCE3EB",
        fg_color="white",
        text_color="#09245B"
    )
    recherche.pack(side="left", fill="x", expand=True, padx=(0, 15))

    bouton_ajouter = ctk.CTkButton(
        actions_frame,
        text="+ Ajouter un patient",
        height=45,
        width=210,
        corner_radius=12,
        fg_color="#09245B",
        hover_color="#06417C",
        font=("Arial", 13, "bold"),
        command=lambda: afficher_formulaire_ajout(
            parent,
            lambda: afficher_page_patients(parent)
        )
    )
    bouton_ajouter.pack(side="right")

    # Carte contenant le tableau
    
    
    table_frame = ctk.CTkScrollableFrame(
    patients_frame,
    fg_color="white",
    corner_radius=15
    )

    table_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=20
    )
    
    colonnes = [
        ("ID", 55),
        ("Nom", 140),
        ("Prénom", 140),
        ("Téléphone", 160),
        ("Adresse", 200),
        ("Actions", 300)
    ]

    # Fonction pour configurer les colonnes
    def configurer_colonnes(frame):
        for i, (nom, largeur) in enumerate(colonnes):
            frame.grid_columnconfigure(
                i,
                minsize=largeur,
                weight=1 if i != 0 else 0
            )

    
    entete = tk.Frame(table_frame, bg="#DCE6F1")
    entete.pack(fill="x", pady=(0, 8))

    configurer_colonnes(entete)

    for i, (nom, largeur) in enumerate(colonnes[:-1]):
        label = tk.Label(
            entete,
            text=nom,
            bg="#DCE6F1",
            fg="#09245B",
            font=("Arial", 12, "bold"),
            pady=14,
            anchor="center"
        )
        label.grid(row=0, column=i, sticky="nsew", padx=3)

    
    def consulter_patient(id_patient):
            

        with Session(engine) as session:
            patient = Patient.obtenir(session, id_patient)

            if patient is None:
                messagebox.showerror("Erreur", "Patient introuvable.")
                return

            # Récupérer les valeurs avant de fermer la session
            infos = {
                "id": patient.id_patient,
                "nom": patient.nom,
                "prenom": patient.prenom,
                "num_tel": patient.num_tel,
                "adresse": patient.adresse
            }

        # Remplacer la page actuelle par la fiche du patient
        for widget in parent.winfo_children():
            widget.destroy()

        page = tk.Frame(parent, bg="#F1F4F9")
        page.pack(fill="both", expand=True)

        # Lien de retour
        ctk.CTkButton(
            page,
            text="← Retour à la liste",
            width=160,
            fg_color="transparent",
            hover_color="#DCE6F1",
            text_color="#09245B",
            font=("Arial", 13),
            command=lambda: afficher_page_patients(parent)
        ).pack(anchor="w", padx=30, pady=(25, 10))

        # Carte de la fiche
        carte = ctk.CTkFrame(
            page,
            fg_color="white",
            corner_radius=18,
            border_width=1,
            border_color="#E2E8F0"
        )
        carte.pack(fill="x", padx=30, pady=10)
        carte.grid_columnconfigure(0, weight=1)
        ##############################
        onglets = ctk.CTkTabview(
        page,
        anchor="w",
        fg_color="#F1F4F9",
        corner_radius=12,
            segmented_button_fg_color="#E3E9F2",         # fond de la barre
            segmented_button_selected_color="#09245B",   # onglet actif
            segmented_button_selected_hover_color="#06417C",
            segmented_button_unselected_color="#E3E9F2",
            segmented_button_unselected_hover_color="#D2DCEA",
            text_color="#0D0C0C"
    )

        onglets.pack(fill="both", expand=True, padx=30, pady=15)
        onglets._segmented_button.configure(
            height=42,
            font=("Arial", 14, "bold")
        )

       
        onglets.add("Passages")
        onglets.add("Évaluations")

        
        page_passages = onglets.tab("Passages")
        page_evaluations= onglets.tab("Évaluations")
       
        
        afficher_historique_passages(page_passages, id_patient, parent, lambda: consulter_patient(id_patient))
        afficher_evaluations_patient(page_evaluations, id_patient, lambda: consulter_patient(id_patient))

        # Nom et numéro
        ctk.CTkLabel(
            carte,
            text=f"{infos['prenom']} {infos['nom']}",
            font=("Arial", 24, "bold"),
            text_color="#09245B"
        ).grid(row=0, column=0, sticky="w", padx=30, pady=(25, 0))

        ctk.CTkLabel(
            carte,
            text=f"N° patient : {infos['id']}",
            font=("Arial", 13),
            text_color="#8A94A6"
        ).grid(row=1, column=0, sticky="w", padx=30)

        # Bouton Modifier 
               
        actions_patient = tk.Frame(carte, bg="white")
        actions_patient.grid(
            row=0, column=1, rowspan=2,
            sticky="ne", padx=30, pady=25
        )

        # Bouton Modifier
        ctk.CTkButton(
            actions_patient,
            text="Modifier",
            width=130,
            height=42,
            corner_radius=10,
            fg_color="#29ABE2",
            hover_color="#1E96C8",
            font=("Arial", 13, "bold"),
            command=lambda: modifier_patient(id_patient)
        ).pack(pady=(0, 10))

        # Bouton Ajouter un passage
        ctk.CTkButton(
            actions_patient,
            text="+ Ajouter un passage",
            width=180,
            height=42,
            corner_radius=10,
            fg_color="#09245B",
            hover_color="#06417C",
            font=("Arial", 13, "bold"),
            command=lambda: afficher_formulaire_passage(
                parent,
                id_patient,
                lambda: consulter_patient(id_patient)
            )
        ).pack()

        # Informations
        details = tk.Frame(carte, bg="white")
        details.grid(row=2, column=0, columnspan=2, sticky="w", padx=30, pady=(15, 25))

        lignes = [
            ("N° Tel :", infos["num_tel"]),
            ("Adresse :", infos["adresse"])
        ]
        for i, (texte, valeur) in enumerate(lignes):
            tk.Label(
                details, text=texte, bg="white", fg="#09245B",
                font=("Arial", 12, "bold")
            ).grid(row=i, column=0, sticky="w", pady=6)
            tk.Label(
                details, text=valeur, bg="white", fg="#26364A",
                font=("Arial", 12)
            ).grid(row=i, column=1, sticky="w", padx=(10, 0), pady=6)
            def charger_passages():
             with Session(engine) as session:
                passages = Passage.historique_patient(session, id_patient)

                return passages

    # Fonction pour actualiser le tableau
    def afficher_patients():

        # Supprimer les anciennes lignes
        for widget in table_frame.winfo_children():
            if widget != entete:
                widget.destroy()

        texte = recherche.get().strip()

        with Session(engine) as session:
            if texte:
                patients = Patient.rechercher(session, texte)
            else:
                patients = session.exec(select(Patient)).all()
            for numero, patient in enumerate(patients, start=1): 
                ligne = tk.Frame(
                    table_frame,
                    bg="white"
                )
                ligne.pack(fill="x", pady=5)

                configurer_colonnes(ligne)

                id_patient = patient.id_patient

                informations = [
                    patient.id_patient,
                    patient.nom,
                    patient.prenom,
                    patient.num_tel,
                    patient.adresse
                ]

                # Affichage des informations dans les colonnes
                for i, valeur in enumerate(informations):

                    label = tk.Label(
                        ligne,
                        text=valeur,
                        bg="white",
                        fg="#26364A",
                        font=("Arial", 12),
                        anchor="center",
                        pady=12
                    )
                    label.grid(
                        row=0,
                        column=i,
                        sticky="nsew",
                        padx=3
                    )

                # Conteneur des boutons
                boutons_frame = tk.Frame(
                    ligne,
                    bg="white"
                )
                boutons_frame.grid(
                    row=0,
                    column=5,
                    sticky="nsew",
                    padx=3
                )

                # Bouton consulter
                bouton_consulter = ctk.CTkButton(
                    boutons_frame,
                    text="Consulter",
                    width=140,
                    height=45,
                    corner_radius=9,
                    fg_color="#DCEEFF",
                    hover_color="#C5E2F8",
                    text_color="#09245B",
                    font=("Arial", 15),
                    command=lambda id=id_patient: consulter_patient(id)
                )
                bouton_consulter.pack(side="left", padx=3)

               

                # Bouton supprimer
                bouton_supprimer = ctk.CTkButton(
                    boutons_frame,
                    text="Supprimer",
                    width=140,
                    height=45,
                    corner_radius=9,
                    fg_color="#FCE4E4",
                    hover_color="#F7CCCC",
                    text_color="#C62828",
                    font=("Arial", 15),
                    command=lambda id=id_patient: supprimer_patient(id)
                )
                bouton_supprimer.pack(side="left", padx=3)

                    # Filtrer à chaque touche tapée
    recherche.bind("<KeyRelease>", lambda event: afficher_patients())

    # Premier affichage
    afficher_patients()

    # Fonction pour modifier un patient
    def modifier_patient(id_patient):

        with Session(engine) as session:
            patient = Patient.obtenir(session, id_patient)

            if patient is None:
                messagebox.showerror("Erreur", "Patient introuvable.")
                return

            # Récupérer les valeurs avant de fermer la session
            valeurs = {
                "nom": patient.nom,
                "prenom": patient.prenom,
                "num_tel": patient.num_tel,
                "adresse": patient.adresse
            }

        # Remplacer la page actuelle par le formulaire
        for widget in parent.winfo_children():
            widget.destroy()

        page = tk.Frame(parent, bg="#F1F4F9")
        page.pack(fill="both", expand=True)

        # Lien de retour
        ctk.CTkButton(
            page,
            text="← Retour à la liste",
            width=160,
            fg_color="transparent",
            hover_color="#DCE6F1",
            text_color="#09245B",
            font=("Arial", 13),
            command=lambda: afficher_page_patients(parent)
        ).pack(anchor="w", padx=30, pady=(25, 10))

        # Carte du formulaire
        carte = ctk.CTkFrame(
            page,
            fg_color="white",
            corner_radius=18,
            border_width=1,
            border_color="#E2E8F0"
        )
        carte.pack(fill="x", padx=30, pady=10)

        ctk.CTkLabel(
            carte,
            text="Modifier le patient",
            font=("Arial", 20, "bold"),
            text_color="#09245B"
        ).grid(row=0, column=0, columnspan=2, sticky="w", padx=30, pady=(25, 10))

        # Champs du formulaire
        champs = {}
        liste_champs = [
            ("nom", "Nom"),
            ("prenom", "Prénom"),
            ("num_tel", "Téléphone"),
            ("adresse", "Adresse")
        ]

        for i, (cle, texte) in enumerate(liste_champs, start=1):
            ctk.CTkLabel(
                carte,
                text=texte,
                font=("Arial", 13, "bold"),
                text_color="#09245B"
            ).grid(row=i, column=0, sticky="w", padx=(30, 15), pady=10)

            entree = ctk.CTkEntry(carte, width=350, height=38)
            entree.grid(row=i, column=1, sticky="w", pady=10)
            entree.insert(0, valeurs[cle])
            champs[cle] = entree

        def enregistrer():
            try:
                with Session(engine) as session:
                    patient = Patient.obtenir(session, id_patient)
                    patient.modifier_patient(
                        session,
                        **{cle: e.get() for cle, e in champs.items()}
                    )
            except ValueError as erreur:
                messagebox.showerror("Erreur", str(erreur))
                return

            messagebox.showinfo("Succès", "Patient modifié.")
            consulter_patient(id_patient)

        # Boutons
        boutons = tk.Frame(carte, bg="white")
        boutons.grid(row=5, column=0, columnspan=2, sticky="w", padx=30, pady=25)

        ctk.CTkButton(
            boutons,
            text="Enregistrer",
            width=140,
            height=42,
            corner_radius=10,
            fg_color="#09245B",
            hover_color="#06417C",
            font=("Arial", 13, "bold"),
            command=enregistrer
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            boutons,
            text="Annuler",
            width=110,
            height=42,
            corner_radius=10,
            fg_color="#EDF0F4",
            hover_color="#DCE3EB",
            text_color="#09245B",
            font=("Arial", 13),
            command=lambda: consulter_patient(id_patient)
        ).pack(side="left")
          


    # Fonction pour supprimer un patient
    def supprimer_patient(id_patient):

        confirmation = messagebox.askyesno(
            "Confirmation",
            "Voulez-vous vraiment supprimer ce patient ?"
        )

        if confirmation:
            with Session(engine) as session:
                patient = Patient.obtenir(session, id_patient)

                if patient:
                    if patient.passages:
                        messagebox.showwarning("Patient", "Ce patient possède un historique de passages.")
                        return
                    patient.supprimer_patient(session)
               

                else:
                    messagebox.showerror(
                        "Erreur",
                        "Patient introuvable."
                    )
                    return

            afficher_patients()
            messagebox.showinfo("Succès", "Patient supprimé.")

    # Premier affichage
    afficher_patients()
