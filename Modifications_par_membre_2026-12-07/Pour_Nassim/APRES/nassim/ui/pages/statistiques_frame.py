import tkinter as tk

import customtkinter as ctk
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session

from dihia.database.database import engine
from dihia.models.patient import Patient  # noqa: F401  (Passage est lié à Patient)
from nassim.services.statistics import NIVEAUX, count_by_priority
from nassim.ui.formatting import couleur_tk

FOND = "#F1F4F9"
BLEU = "#09245B"


def afficher_page_statistiques(parent):

    # Supprimer les anciens éléments de la page
    for widget in parent.winfo_children():
        widget.destroy()

    page = tk.Frame(parent, bg=FOND)
    page.pack(fill="both", expand=True)

    tk.Label(
        page,
        text="Statistiques",
        bg=FOND,
        fg=BLEU,
        font=("Arial", 23, "bold"),
    ).pack(anchor="w", padx=30, pady=25)

    carte = ctk.CTkFrame(page, fg_color="white", corner_radius=15)
    carte.pack(fill="x", padx=30, pady=10)

    ctk.CTkLabel(
        carte,
        text="Répartition des évaluations par priorité",
        font=("Arial", 16, "bold"),
        text_color=BLEU,
    ).grid(row=0, column=0, columnspan=3, sticky="w", padx=30, pady=(20, 5))

    barres = {}
    compteurs = {}
    for ligne, niveau in enumerate(NIVEAUX, start=1):
        ctk.CTkLabel(
            carte,
            text=niveau,
            font=("Arial", 16, "bold"),
            text_color=couleur_tk(niveau),
        ).grid(row=ligne, column=0, sticky="w", padx=(30, 15), pady=12)

        barre = ctk.CTkProgressBar(
            carte,
            width=500,
            height=22,
            progress_color=couleur_tk(niveau),
            fg_color="#E8EDF3",
        )
        barre.set(0)
        barre.grid(row=ligne, column=1, pady=12)

        compteur = ctk.CTkLabel(carte, text="0", font=("Arial", 16), text_color="#26364A")
        compteur.grid(row=ligne, column=2, padx=15)

        barres[niveau] = barre
        compteurs[niveau] = compteur

    message = ctk.CTkLabel(page, text="", text_color="#C62828", font=("Arial", 13))
    message.pack(anchor="w", padx=30)

    def actualiser():
        if not message.winfo_exists():  # la page a été quittée
            return
        try:
            with Session(engine) as session:
                repartition = count_by_priority(session)
        except SQLAlchemyError as erreur:
            message.configure(text=f"Base de données indisponible : {erreur}")
        else:
            message.configure(text="")
            maximum = max(repartition.values()) or 1
            for niveau, nombre in repartition.items():
                barres[niveau].set(nombre / maximum)
                compteurs[niveau].configure(text=str(nombre))
        message.after(2000, actualiser)

    actualiser()