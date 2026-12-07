import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session

from ibrahim.box import Box


def afficher_page_file_attente(parent, moteur, charger_file):
    for element in parent.winfo_children():
        element.destroy()

    page = tk.Frame(parent, bg="#F1F4F9")
    page.pack(fill="both", expand=True)

    titre = tk.Label(
        page,
        text="File d'attente",
        bg="#F1F4F9",
        fg="#09245B",
        font=("Arial", 23, "bold")
    )
    titre.pack(anchor="w", padx=30, pady=25)

    actions = tk.Frame(page, bg="#F1F4F9")
    actions.pack(fill="x", padx=30, pady=(0, 10))
    choix_box = ctk.CTkComboBox(actions, values=["Aucun box libre"], state="readonly", width=160)
    choix_box.pack(side="left", padx=(0, 10))

    def prendre_en_charge():
        try:
            if choix_box.get() == "Aucun box libre":
                raise ValueError("Choisissez un box libre.")
            with Session(moteur) as session:
                attente = charger_file(session)
                box = Box.obtenir(session, int(choix_box.get()))
                if box is None:
                    raise ValueError("Ce box n'existe plus.")
                consultation = attente.prendre_en_charge(box, session)
                if consultation is None:
                    raise ValueError("Le passage ou le box n'est plus disponible.")
        except ValueError as erreur:
            messagebox.showwarning("Prise en charge", str(erreur), parent=parent)
        except SQLAlchemyError:
            messagebox.showerror("Erreur", "La prise en charge n'a pas pu être enregistrée.", parent=parent)
        afficher_page_file_attente(parent, moteur, charger_file)

    bouton_prendre = ctk.CTkButton(
        actions, text="Prendre le prochain passage", fg_color="#09245B", hover_color="#06417C",
        state="disabled", command=prendre_en_charge
    )
    bouton_prendre.pack(side="left")
    bouton_actualiser = ctk.CTkButton(
        actions, text="Actualiser", fg_color="#09245B", hover_color="#06417C",
        command=lambda: afficher_page_file_attente(parent, moteur, charger_file)
    )
    bouton_actualiser.pack(side="right")

    liste = ctk.CTkScrollableFrame(page, fg_color="white", corner_radius=15)
    liste.pack(fill="both", expand=True, padx=25, pady=20)

    try:
        with Session(moteur) as session:
            attente = charger_file(session)
            numeros = []
            for box in Box.lister(session):
                if box.libre:
                    numeros.append(str(box.numero))
            lignes = []
            for element in attente.lister_elements():
                priorite = "P" + str(element[0])
                arrivee = element[1].strftime("%d/%m/%Y %H:%M")
                passage = element[3]
                nom = "Patient introuvable"
                if passage.patient is not None:
                    nom = passage.patient.prenom + " " + passage.patient.nom
                lignes.append([passage.id_passage, nom, priorite, arrivee, passage.motif])
    except ValueError as erreur:
        ctk.CTkLabel(liste, text=str(erreur), text_color="#C62828").pack(padx=20, pady=20)
        return
    except SQLAlchemyError:
        ctk.CTkLabel(liste, text="Impossible de charger la file d'attente.", text_color="#C62828").pack(padx=20, pady=20)
        return

    if numeros:
        choix_box.configure(values=numeros)
        choix_box.set(numeros[0])
        if lignes:
            bouton_prendre.configure(state="normal")

    colonnes = [("Passage", 80), ("Patient", 180), ("Priorité", 90), ("Arrivée", 170), ("Motif", 300)]
    for colonne, (nom, largeur) in enumerate(colonnes):
        liste.grid_columnconfigure(colonne, minsize=largeur, weight=1 if colonne == 4 else 0)
        entete = tk.Label(liste, text=nom, bg="#DCE6F1", fg="#09245B", font=("Arial", 13, "bold"))
        entete.grid(row=0, column=colonne, sticky="nsew", padx=1, pady=(0, 8))

    couleurs = {"P1": "#D32F2F", "P2": "#F57C00", "P3": "#FBC02D", "P4": "#388E3C"}
    if not lignes:
        message = ctk.CTkLabel(liste, text="Aucun passage évalué en attente.", text_color="#26364A")
        message.grid(row=1, column=0, columnspan=5, padx=20, pady=20)

    for numero, valeurs in enumerate(lignes, start=1):
        for colonne, valeur in enumerate(valeurs):
            couleur = "#26364A"
            if colonne == 2:
                couleur = couleurs[valeur]
            cellule = tk.Label(
                liste, text=valeur, bg="white", fg=couleur, font=("Arial", 13),
                anchor="w", justify="left", wraplength=colonnes[colonne][1] - 20
            )
            cellule.grid(row=numero, column=colonne, sticky="nsew", padx=6, pady=8)
