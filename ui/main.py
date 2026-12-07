import tkinter as tk

from sqlmodel import SQLModel

from database.database import engine
from ui.component.sidebar import creer_sidebar
from ui.navigation import Navigator
from ui.pages.dashboard_frame import afficher_page_dashboard
from ui.pages.patients_frame import afficher_page_patients
from ui.pages.provisoire_frame import afficher_page_provisoire
from ui.pages.statistiques_frame import afficher_page_statistiques

SQLModel.metadata.create_all(engine)  # crée les tables qui manquent

navigator = Navigator()
pages = {
    "Accueil": afficher_page_dashboard,
    "Patients": afficher_page_patients,
    "File d'attente": lambda zone: afficher_page_provisoire(zone, "File d'attente"),
    "Boxes": lambda zone: afficher_page_provisoire(zone, "Boxes"),
    "Statistiques": afficher_page_statistiques,
}
for nom in pages:
    navigator.register(nom, nom)


def aller_a(nom):
    navigator.show_screen(nom)
    pages[nom](main_area)


actions = {nom: (lambda n=nom: aller_a(n)) for nom in pages}

fenetre = tk.Tk()  # créer la fenetre principale du code
creer_sidebar(fenetre, actions)
fenetre.title("Gestion des urgences hospitalieres")

fenetre.geometry("1200x750")
fenetre.configure(bg="#F1F4F9")
titre = tk.Label(
    fenetre,
    text="Bienvenue dans UrgenceFlow",
    font=("Arial", 22, "bold"),
    bg="#F1F4F9",
    fg="#09245B",
)
titre.pack(pady=10)

# main area
main_area = tk.Frame(fenetre, bg="#F1F4F9")
main_area.pack(side="right", fill="both", expand=True)
aller_a("Accueil")

fenetre.mainloop()  # une loop qui permet à la fenetre tkinter de rester ouverte