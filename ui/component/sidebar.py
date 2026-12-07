import customtkinter as ctk


def creer_sidebar(parent, actions=None):  # CHANGEMENT 1 : on reçoit les actions des boutons
def creer_sidebar(parent, actions=None, utilisateur=None):
    actions = actions or {}

    sidebar = ctk.CTkFrame(
        parent,
        fg_color="#09245B",
        width=230,
        corner_radius=0
    )
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    # Titre
    titre = ctk.CTkLabel(
        sidebar,
        text="UrgenceFlow",
        text_color="white",
        font=("Arial", 22, "bold")
    )
    titre.pack(pady=(35, 40))

    menus = [
        "Accueil",
        "Patients",
        "File d'attente",
        "Boxes",
        "Statistiques",
        "Mon profil"

    ]

    # Ajouter ce menu uniquement pour l'administrateur
    if utilisateur and utilisateur.est_admin():
        menus.append("Gestion des utilisateurs")

    # Création des boutons
    for menu in menus:
        bouton = ctk.CTkButton(
            sidebar,
            text=menu,
            height=45,
            corner_radius=10,
            fg_color="transparent",
            hover_color="#1D4380",
            text_color="white",
            font=("Arial", 16, "bold"),
            anchor="w",
            command=actions.get(menu)  # CHANGEMENT 2 : le bouton lance son action
            command=actions.get(menu)
        )

        bouton.pack(fill="x", padx=12, pady=6)

    return sidebar
    # Déconnexion
    bouton_deconnexion = ctk.CTkButton(
        sidebar,
        text="Déconnexion",
        height=45,
        corner_radius=10,
        fg_color="#FCE4E4",
        hover_color="#F5CACA",
        text_color="#D9534F",
        font=("Arial", 16, "bold"),
        anchor="w",
        command=actions.get("Déconnexion")
    )
    bouton_deconnexion.pack(side="bottom", fill="x", padx=12, pady=20)

    return sidebar
