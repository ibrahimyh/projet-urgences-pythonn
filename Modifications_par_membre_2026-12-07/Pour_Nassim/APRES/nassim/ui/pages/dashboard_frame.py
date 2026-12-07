import tkinter as tk

import customtkinter as ctk
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session

from dihia.database.database import engine
from dihia.models.patient import Patient  # noqa: F401  (Passage est lié à Patient)
from nassim.services.statistics import NIVEAUX, refresh_dashboard
from nassim.ui.formatting import couleur_tk, duree_lisible

FOND = "#F1F4F9"
BLEU = "#09245B"
TEXTE = "#26364A"
GRIS = "#6B7A90"
PISTE = "#E8EDF3"

# couleur d'accent de chaque carte du haut
ORANGE = "#F57C00"
BLEU_CLAIR = "#1E88E5"
VERT = "#388E3C"
VIOLET = "#5E35B1"


def _carte_indicateur(parent, colonne, titre, accent):
    """Petite carte blanche avec une barre de couleur, un titre et un grand chiffre."""
    carte = ctk.CTkFrame(parent, fg_color="white", corner_radius=15)
    carte.grid(row=0, column=colonne, sticky="nsew", padx=8, pady=5)

    ctk.CTkFrame(carte, fg_color=accent, height=6, corner_radius=3).pack(
        fill="x", padx=20, pady=(14, 0)
    )
    ctk.CTkLabel(
        carte, text=titre, font=("Arial", 13), text_color=GRIS
    ).pack(anchor="w", padx=22, pady=(12, 0))
    valeur = ctk.CTkLabel(
        carte, text="0", font=("Arial", 34, "bold"), text_color=accent
    )
    valeur.pack(anchor="w", padx=22, pady=(0, 16))
    return valeur


def _carte_section(parent, ligne, colonne, titre):
    """Grande carte blanche avec un titre ; renvoie la carte pour y ajouter des widgets."""
    carte = ctk.CTkFrame(parent, fg_color="white", corner_radius=15)
    carte.grid(row=ligne, column=colonne, sticky="nsew", padx=8, pady=8)
    ctk.CTkLabel(
        carte, text=titre, font=("Arial", 16, "bold"), text_color=BLEU
    ).pack(anchor="w", padx=24, pady=(20, 8))
    return carte


def afficher_page_dashboard(parent):

    # Supprimer les anciens éléments de la page
    for widget in parent.winfo_children():
        widget.destroy()

    page = tk.Frame(parent, bg=FOND)
    page.pack(fill="both", expand=True, padx=22, pady=10)

    # ---------- En-tête ----------
    entete = tk.Frame(page, bg=FOND)
    entete.pack(fill="x", padx=8, pady=(10, 5))
    tk.Label(
        entete, text="Tableau de bord", bg=FOND, fg=BLEU, font=("Arial", 23, "bold")
    ).pack(anchor="w")
    tk.Label(
        entete,
        text="Situation du service des urgences, mise à jour automatiquement",
        bg=FOND,
        fg=GRIS,
        font=("Arial", 12),
    ).pack(anchor="w")

    # Message d'erreur (vide tant que tout va bien)
    message = tk.Label(page, text="", bg=FOND, fg="#C62828", font=("Arial", 12, "bold"))
    message.pack(anchor="w", padx=8)

    # ---------- Ligne 1 : quatre indicateurs ----------
    haut = tk.Frame(page, bg=FOND)
    haut.pack(fill="x")
    for colonne in range(4):
        haut.columnconfigure(colonne, weight=1, uniform="indicateurs")

    v_attente = _carte_indicateur(haut, 0, "Patients en attente", ORANGE)
    v_consult = _carte_indicateur(haut, 1, "En consultation", BLEU_CLAIR)
    v_termines = _carte_indicateur(haut, 2, "Patients terminés", VERT)
    v_moyenne = _carte_indicateur(haut, 3, "Attente moyenne", VIOLET)

    # ---------- Ligne 2 : priorités et boxes ----------
    bas = tk.Frame(page, bg=FOND)
    bas.pack(fill="both", expand=True)
    bas.columnconfigure(0, weight=3, uniform="bas")
    bas.columnconfigure(1, weight=2, uniform="bas")

    # Carte des priorités
    carte_prio = _carte_section(bas, 0, 0, "Évaluations par priorité")
    barres, compteurs = {}, {}
    for niveau in NIVEAUX:
        ligne = tk.Frame(carte_prio, bg="white")
        ligne.pack(fill="x", padx=24, pady=7)
        ctk.CTkLabel(
            ligne,
            text=niveau,
            width=44,
            height=30,
            corner_radius=8,
            fg_color=couleur_tk(niveau),
            text_color="white",
            font=("Arial", 14, "bold"),
        ).pack(side="left")
        barre = ctk.CTkProgressBar(
            ligne,
            height=16,
            progress_color=couleur_tk(niveau),
            fg_color=PISTE,
        )
        barre.set(0)
        barre.pack(side="left", fill="x", expand=True, padx=15)
        compteur = ctk.CTkLabel(
            ligne, text="0", width=40, font=("Arial", 16, "bold"), text_color=TEXTE
        )
        compteur.pack(side="left")
        barres[niveau] = barre
        compteurs[niveau] = compteur
    tk.Frame(carte_prio, bg="white", height=14).pack()

    # Carte des boxes et des consultations
    carte_boxes = _carte_section(bas, 0, 1, "Boxes et consultations")
    texte_boxes = ctk.CTkLabel(
        carte_boxes, text="0 / 0 boxes occupés", font=("Arial", 15), text_color=TEXTE
    )
    texte_boxes.pack(anchor="w", padx=24)
    barre_boxes = ctk.CTkProgressBar(
        carte_boxes, height=18, progress_color=BLEU_CLAIR, fg_color=PISTE
    )
    barre_boxes.set(0)
    barre_boxes.pack(fill="x", padx=24, pady=(8, 4))
    texte_taux = ctk.CTkLabel(
        carte_boxes, text="Taux d'occupation : 0 %", font=("Arial", 12), text_color=GRIS
    )
    texte_taux.pack(anchor="w", padx=24, pady=(0, 18))

    texte_consult = ctk.CTkLabel(
        carte_boxes,
        text="Consultations terminées : 0",
        font=("Arial", 15),
        text_color=TEXTE,
    )
    texte_consult.pack(anchor="w", padx=24)
    texte_en_cours = ctk.CTkLabel(
        carte_boxes, text="En cours : 0", font=("Arial", 15), text_color=TEXTE
    )
    texte_en_cours.pack(anchor="w", padx=24, pady=(4, 20))

    # ---------- Mise à jour ----------
    def actualiser():
        if not message.winfo_exists():  # la page a été quittée
            return
        try:
            with Session(engine) as session:
                donnees = refresh_dashboard(session)
        except SQLAlchemyError as erreur:
            message.config(text=f"Base de données indisponible : {erreur}")
        else:
            message.config(text="")
            statut = donnees["par_statut"]
            prio = donnees["par_priorite"]
            boxes = donnees["boxes"]
            cons = donnees["consultations"]

            v_attente.configure(text=str(statut["EN_ATTENTE"]))
            v_consult.configure(text=str(statut["EN_CONSULTATION"]))
            v_termines.configure(text=str(statut["TERMINE"]))
            v_moyenne.configure(
                text=duree_lisible(donnees["attente_moyenne"]), font=("Arial", 26, "bold")
            )

            maximum = max(prio.values()) or 1
            for niveau in NIVEAUX:
                barres[niveau].set(prio[niveau] / maximum)
                compteurs[niveau].configure(text=str(prio[niveau]))

            texte_boxes.configure(
                text=f"{boxes['occupes']} / {boxes['total']} boxes occupés"
            )
            barre_boxes.set(boxes["taux"])
            texte_taux.configure(text=f"Taux d'occupation : {boxes['taux']:.0%}")
            texte_consult.configure(text=f"Consultations terminées : {cons['terminees']}")
            texte_en_cours.configure(text=f"En cours : {cons['en_cours']}")
        message.after(2000, actualiser)  # relire la base dans 2 secondes

    actualiser()
