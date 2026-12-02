import customtkinter as ctk


def creer_sidebar(parent, actions=None):  # CHANGEMENT 1 : on reçoit les actions des boutons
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
        "Statistiques"
    ]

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
        )

        bouton.pack(fill="x", padx=12, pady=6)

    return sidebar