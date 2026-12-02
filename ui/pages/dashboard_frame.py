import tkinter as tk

import customtkinter as ctk
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session

from database.database import engine
from models.patient import Patient  # noqa: F401  (Passage est lié à Patient)
from services.statistics import refresh_dashboard
from ui.formatting import texte_dashboard

FOND = "#F1F4F9"
BLEU = "#09245B"


def afficher_page_dashboard(parent):

    # Supprimer les anciens éléments de la page
    for widget in parent.winfo_children():
        widget.destroy()

    page = tk.Frame(parent, bg=FOND)
    page.pack(fill="both", expand=True)

    tk.Label(
        page,
        text="Tableau de bord",
        bg=FOND,
        fg=BLEU,
        font=("Arial", 23, "bold"),
    ).pack(anchor="w", padx=30, pady=25)

    carte = ctk.CTkFrame(page, fg_color="white", corner_radius=15)
    carte.pack(fill="x", padx=30, pady=10)

    resume = tk.Label(
        carte,
        bg="white",
        fg="#26364A",
        font=("Arial", 14),
        justify="left",
        anchor="w",
    )
    resume.pack(fill="x", padx=30, pady=25)

    def actualiser():
        if not resume.winfo_exists():  # la page a été quittée
            return
        try:
            with Session(engine) as session:
                donnees = refresh_dashboard(session)
        except SQLAlchemyError as erreur:
            resume.config(text=f"Base de données indisponible : {erreur}")
        else:
            resume.config(text=texte_dashboard(donnees))
        resume.after(2000, actualiser)  # relire la base dans 2 secondes

    actualiser()