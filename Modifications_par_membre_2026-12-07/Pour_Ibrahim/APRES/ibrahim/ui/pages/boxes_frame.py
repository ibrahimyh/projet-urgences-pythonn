import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session

from ibrahim.box import Box
from ibrahim.consultation import Consultation
from ibrahim.consultation_enregistree import ConsultationEnregistree


def afficher_page_boxes(parent, moteur, classe_passage):
    for element in parent.winfo_children():
        element.destroy()

    page = tk.Frame(parent, bg="#F1F4F9")
    page.pack(fill="both", expand=True)

    titre = tk.Label(page, text="Boxes", bg="#F1F4F9", fg="#09245B", font=("Arial", 23, "bold"))
    titre.pack(anchor="w", padx=30, pady=25)

    bouton_actualiser = ctk.CTkButton(
        page, text="Actualiser", fg_color="#09245B", hover_color="#06417C",
        command=lambda: afficher_page_boxes(parent, moteur, classe_passage)
    )
    bouton_actualiser.pack(anchor="e", padx=30, pady=(0, 10))

    liste = ctk.CTkScrollableFrame(page, fg_color="transparent")
    liste.pack(fill="both", expand=True, padx=25, pady=(0, 20))

    def terminer_consultation(id_consultation):
        try:
            with Session(moteur) as session:
                enregistrement = ConsultationEnregistree.obtenir(session, id_consultation)
                if enregistrement is None or enregistrement.heure_fin is not None:
                    raise ValueError("Cette consultation n'est plus en cours.")
                passage = session.get(classe_passage, enregistrement.id_passage)
                box = Box.obtenir(session, enregistrement.id_box)
                if passage is None or box is None:
                    raise ValueError("Le passage ou le box est introuvable.")
                consultation = Consultation.depuis_enregistrement(enregistrement, passage, box)
                if not consultation.terminer():
                    raise ValueError("Cette consultation n'est plus en cours.")
                consultation.enregistrer(session)
        except ValueError as erreur:
            messagebox.showwarning("Consultation", str(erreur), parent=parent)
        except SQLAlchemyError:
            messagebox.showerror("Erreur", "La fin de consultation n'a pas pu être enregistrée.", parent=parent)
        afficher_page_boxes(parent, moteur, classe_passage)

    try:
        with Session(moteur) as session:
            boxes = Box.lister(session)
            consultations = {}
            for enregistrement in ConsultationEnregistree.lister_en_cours(session):
                consultations[enregistrement.id_box] = enregistrement

            if not boxes:
                message = ctk.CTkLabel(liste, text="Aucun box enregistré.", text_color="#26364A")
                message.pack(padx=20, pady=20)

            for box in boxes:
                carte = ctk.CTkFrame(liste, fg_color="white", corner_radius=15)
                carte.pack(fill="x", pady=8)

                entete = tk.Frame(carte, bg="white")
                entete.pack(fill="x", padx=20, pady=(15, 5))
                nom = tk.Label(entete, text="Box " + str(box.numero), bg="white", fg="#09245B", font=("Arial", 17, "bold"))
                nom.pack(side="left")

                enregistrement = consultations.get(box.numero)
                statut = "Libre"
                couleur = "#388E3C"
                if not box.libre or enregistrement is not None:
                    statut = "Occupé"
                    couleur = "#D32F2F"
                disponibilite = tk.Label(entete, text=statut, bg="white", fg=couleur, font=("Arial", 14, "bold"))
                disponibilite.pack(side="right")

                localisation = "Salle : " + (box.salle or "Non renseignée")
                localisation += " — Bâtiment : " + (box.batiment or "Non renseigné")
                ctk.CTkLabel(carte, text=localisation, text_color="#26364A").pack(anchor="w", padx=20, pady=(0, 10))

                if enregistrement is not None:
                    texte = "Passage " + str(enregistrement.id_passage)
                    passage = session.get(classe_passage, enregistrement.id_passage)
                    if passage is not None and passage.patient is not None:
                        texte += " — " + passage.patient.prenom + " " + passage.patient.nom
                    texte += " — Début : " + enregistrement.heure_debut.strftime("%H:%M")
                    ctk.CTkLabel(carte, text=texte, text_color="#26364A").pack(anchor="w", padx=20, pady=(0, 10))
                    bouton_terminer = ctk.CTkButton(
                        carte, text="Terminer la consultation", fg_color="#09245B", hover_color="#06417C",
                        command=lambda identifiant=enregistrement.id_consultation: terminer_consultation(identifiant)
                    )
                    bouton_terminer.pack(anchor="e", padx=20, pady=(0, 15))
    except SQLAlchemyError:
        message = ctk.CTkLabel(liste, text="Impossible de charger les boxes.", text_color="#C62828")
        message.pack(padx=20, pady=20)
