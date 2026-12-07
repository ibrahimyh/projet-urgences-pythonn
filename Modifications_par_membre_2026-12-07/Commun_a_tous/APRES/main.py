import customtkinter as ctk

from dihia.database.database import engine
from commun.raccordement import preparer_application
from ibrahim.file_attente import FileAttente
from dihia.models.Passage import Passage
from imene.repositories.evaluation import Evaluation
from imene.repositories.priorite import PrioriteDB
from dihia.ui.component.sidebar import creer_sidebar
from ibrahim.ui.pages.boxes_frame import afficher_page_boxes
from dihia.ui.pages.connexion_frame import afficher_page_connexion, deconnecter
from nassim.ui.pages.dashboard_frame import afficher_page_dashboard
from ibrahim.ui.pages.file_attente_frame import afficher_page_file_attente
from dihia.ui.pages.gestion_utilisateurs_frame import afficher_page_gestion_utilisateurs
from dihia.ui.pages.mon_profil_frame import afficher_page_profil
from dihia.ui.pages.patients_frame import afficher_page_patients
from nassim.ui.pages.statistiques_frame import afficher_page_statistiques
from nassim.ui.navigation import Navigator


def charger_file(session):
    return FileAttente.charger(session, Passage, Evaluation, PrioriteDB)


def creer_fenetre():
    preparer_application()
    ctk.set_appearance_mode("light")
    fenetre = ctk.CTk()
    fenetre.title("UrgenceFlow — Gestion des urgences")
    fenetre.geometry("1400x850")
    fenetre.minsize(1200, 700)
    fenetre.configure(fg_color="#F1F4F9")

    def afficher_application(utilisateur):
        for widget in fenetre.winfo_children():
            widget.destroy()

        zone = ctk.CTkFrame(fenetre, fg_color="#F1F4F9", corner_radius=0)
        navigator = Navigator()

        def afficher_page(nom):
            navigator.show_screen(nom)
            for widget in zone.winfo_children():
                widget.destroy()
            if nom == "Accueil":
                afficher_page_dashboard(zone)
            elif nom == "Patients":
                afficher_page_patients(zone)
            elif nom == "File d'attente":
                afficher_page_file_attente(zone, engine, charger_file)
            elif nom == "Boxes":
                afficher_page_boxes(zone, engine, Passage)
            elif nom == "Statistiques":
                afficher_page_statistiques(zone)
            elif nom == "Mon profil":
                afficher_page_profil(zone, utilisateur)
            elif nom == "Gestion des utilisateurs":
                afficher_page_gestion_utilisateurs(zone, utilisateur)

        actions = {}
        for nom in ("Accueil", "Patients", "File d'attente", "Boxes",
                    "Statistiques", "Mon profil", "Gestion des utilisateurs"):
            navigator.register(nom, nom)
            actions[nom] = lambda choix=nom: afficher_page(choix)
        actions["Déconnexion"] = lambda: deconnecter(fenetre, afficher_application)
        creer_sidebar(fenetre, actions, utilisateur)
        zone.pack(side="right", fill="both", expand=True)
        afficher_page("Accueil")

    afficher_page_connexion(fenetre, afficher_application)
    return fenetre


def main():
    fenetre = creer_fenetre()
    fenetre.mainloop()
    engine.dispose()


if __name__ == "__main__":
    main()
