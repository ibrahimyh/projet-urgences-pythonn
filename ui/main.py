
import customtkinter as ctk

from ui.component.sidebar import creer_sidebar
from ui.pages.connexion_frame import afficher_page_connexion, deconnecter
from ui.pages.gestion_utilisateurs_frame import afficher_page_gestion_utilisateurs
from ui.pages.mon_profil_frame import afficher_page_profil
from ui.pages.patients_frame import afficher_page_patients

fenetre = ctk.CTk()
fenetre.title("Gestion des urgences hospitalières")
fenetre.geometry("1200x750")
fenetre.configure(fg_color="#F1F4F9")


def afficher_application(utilisateur):

    # Vider la fenêtre
    for widget in fenetre.winfo_children():
        widget.destroy()

    # Créer la zone principale AVANT les actions
    main_area = ctk.CTkFrame(
        fenetre,
        fg_color="#F1F4F9",
        corner_radius=0
    )
    main_area.pack(side="right", fill="both", expand=True)

    # Fonction qui affiche une page dans la zone principale
    def afficher_page(nom_page):

        # Vider la page précédente
        for widget in main_area.winfo_children():
            widget.destroy()

        if nom_page == "Accueil":
            titre = ctk.CTkLabel(
                main_area,
                text=f"Bienvenue dans UrgenceFlow, {utilisateur.prenom} !",
                font=("Arial", 22, "bold"),
                text_color="#09245B"
            )
            titre.pack(pady=20)

        elif nom_page == "Patients":
            afficher_page_patients(main_area)

        elif nom_page == "Gestion des utilisateurs":
            afficher_page_gestion_utilisateurs(
                main_area,
                utilisateur
            )
        elif nom_page == "Mon profil":
            afficher_page_profil(main_area, utilisateur)

        else:
            titre = ctk.CTkLabel(
                main_area,
                text=f"Page {nom_page} en cours de développement",
                font=("Arial", 22, "bold"),
                text_color="#09245B"
            )
            titre.pack(pady=20)

    # Actions associées aux boutons de la sidebar
    actions = {
        "Accueil": lambda: afficher_page("Accueil"),
        "Patients": lambda: afficher_page("Patients"),
        "File d'attente": lambda: afficher_page("File d'attente"),
        "Boxes": lambda: afficher_page("Boxes"),
        "Statistiques": lambda: afficher_page("Statistiques"),
        "Gestion des utilisateurs": lambda: afficher_page(
            "Gestion des utilisateurs"
        ),
        "Déconnexion": lambda: deconnecter(
            fenetre,
            afficher_application
        ),
        "Mon profil": lambda: afficher_page("Mon profil"),
    }

    # Créer la sidebar
    creer_sidebar(
        fenetre,
        actions,
        utilisateur
    )

    # Page affichée par défaut après connexion
    afficher_page("Accueil")


afficher_page_connexion(
    fenetre,
    afficher_application
)

fenetre.mainloop()
