
from tkinter import messagebox

import customtkinter as ctk
from sqlmodel import Session

from dihia.database.database import engine
from dihia.models.utilisateur import Utilisateur


def afficher_page_connexion(parent, callback_connexion):

    # Fond de la page
    page = ctk.CTkFrame(
        parent,
        fg_color="#CDEBFF",
        corner_radius=0
    )
    page.pack(fill="both", expand=True)

    # Carte centrale
    carte = ctk.CTkFrame(
        page,
        width=650,
        height=570,
        fg_color="#E8F4FD",
        corner_radius=25
    )
    carte.place(relx=0.5, rely=0.5, anchor="center")
    carte.pack_propagate(False)

    # Titre
    titre = ctk.CTkLabel(
        carte,
        text="Bienvenue dans UrgenceFlow!",
        font=("Arial", 30, "bold"),
        text_color="#09245B"
    )
    titre.pack(pady=(45, 35))

    # Champ e-mail
    label_email = ctk.CTkLabel(
        carte,
        text="Adresse e-mail",
        font=("Arial", 16),
        text_color="#09245B"
    )
    label_email.pack(anchor="w", padx=65)

    champ_email = ctk.CTkEntry(
        carte,
        width=520,
        height=48,
        corner_radius=25,
        placeholder_text="Entrez votre adresse e-mail",
        font=("Arial", 14)
    )
    champ_email.pack(pady=(8, 22))

    # Champ mot de passe
    label_mdp = ctk.CTkLabel(
        carte,
        text="Mot de passe",
        font=("Arial", 16),
        text_color="#09245B"
    )
    label_mdp.pack(anchor="w", padx=65)

   # Conteneur du champ mot de passe et du bouton
    cadre_mdp = ctk.CTkFrame(
        carte,
     fg_color="transparent",
    width=520,
    height=48
    )
    cadre_mdp.pack(pady=(8, 30))
    cadre_mdp.pack_propagate(False)

# Champ mot de passe
    champ_mdp = ctk.CTkEntry(
    cadre_mdp,
    width=465,
    height=48,
    corner_radius=25,
    placeholder_text="Entrez votre mot de passe",
    show="*",
    font=("Arial", 14)
    )
    champ_mdp.pack(side="left", fill="y")

# Fonction pour afficher ou masquer le mot de passe
    def afficher_mdp():
        if champ_mdp.cget("show") == "*":
            champ_mdp.configure(show="")
            bouton_oeil.configure(text="Masquer")
        else:
            champ_mdp.configure(show="*")
            bouton_oeil.configure(text="Afficher")

# Bouton à droite du champ
    bouton_oeil = ctk.CTkButton(
    cadre_mdp,
    text="Afficher",
    width=55,
    height=40,
    fg_color="transparent",
    hover_color="#D5EBF8",
    text_color="#087EAD",
    command=afficher_mdp
    )
    bouton_oeil.place(relx=1, rely=0.5, anchor="e")

    def connecter():

        email = champ_email.get().strip()
        mot_de_passe = champ_mdp.get()

        if not email or not mot_de_passe:
            messagebox.showwarning(
            "Champs obligatoires",
            "Veuillez saisir votre e-mail et votre mot de passe."
        )
            return

        with Session(engine) as session:
            utilisateur = Utilisateur.se_connecter(
            session,
            email,
            mot_de_passe
        )

        if utilisateur:
           callback_connexion(utilisateur)
        else:
            messagebox.showerror(
            "Erreur de connexion",
            "E-mail ou mot de passe incorrect."
        )

    # Bouton connexion
    bouton_connexion = ctk.CTkButton(
        carte,
        text="Continuer",
        width=520,
        height=50,
        corner_radius=25,
        fg_color="#09245B",
        hover_color="#123D7A",
        font=("Arial", 18),
        command=connecter

    )
    bouton_connexion.pack(pady=10)

    # Accès à l'inscription
    inscription = ctk.CTkLabel(
        carte,
        text="Vous n'avez pas de compte ? Inscrivez-vous",
        font=("Arial", 14),
        text_color="#087EAD",
        cursor="hand2"
    )
    inscription.pack(pady=15)

    return page

def deconnecter(parent, callback_connexion):
    reponse = messagebox.askyesno(
        "Déconnexion",
        "Voulez-vous vraiment vous déconnecter ?"
    )

    if reponse:
        for widget in parent.winfo_children():
            widget.destroy()

        afficher_page_connexion(parent, callback_connexion)
