
from tkinter import messagebox

import customtkinter as ctk
from sqlmodel import Session

from dihia.database.database import engine
from dihia.models.utilisateur import Utilisateur


def afficher_page_profil(parent, utilisateur_connecte):

    # Conteneur principal
    frame = ctk.CTkFrame(parent, fg_color="transparent")
    frame.pack(fill="both", expand=True, padx=30, pady=25)

    # Titre
    titre = ctk.CTkLabel(
        frame,
        text="Mon profil",
        font=("Arial", 25, "bold")
    )
    titre.pack(anchor="w", pady=(0, 20))

    # Récupération des informations de l'utilisateur
    with Session(engine) as session:
        utilisateur = session.get(
            Utilisateur,
            utilisateur_connecte.id_utilisateur
        )

        if utilisateur is None:
            messagebox.showerror("Erreur", "Utilisateur introuvable.")
            return

        nom = utilisateur.nom
        prenom = utilisateur.prenom
        email = utilisateur.email
        role = utilisateur.role

    # Informations du compte
    profil_frame = ctk.CTkFrame(frame)
    profil_frame.pack(fill="x", pady=10)

    ctk.CTkLabel(
        profil_frame,
        text="Informations du compte",
        font=("Arial", 18, "bold")
    ).pack(anchor="w", padx=20, pady=(15, 10))

    informations = [
        ("Nom", nom),
        ("Prénom", prenom),
        ("Adresse e-mail", email),
        ("Rôle", role)
    ]

    for libelle, valeur in informations:
        ctk.CTkLabel(
            profil_frame,
            text=f"{libelle} : {valeur}",
            font=("Arial", 14)
        ).pack(anchor="w", padx=20, pady=5)

    # Formulaire de changement de mot de passe
    mdp_frame = ctk.CTkFrame(frame)
    mdp_frame.pack(fill="x", pady=15)

    ctk.CTkLabel(
        mdp_frame,
        text="Changer mon mot de passe",
        font=("Arial", 18, "bold")
    ).pack(anchor="w", padx=20, pady=(15, 15))

    ctk.CTkLabel(
        mdp_frame,
        text="Ancien mot de passe"
    ).pack(anchor="w", padx=20)

    champ_ancien = ctk.CTkEntry(
        mdp_frame,
        width=350,
        show="*"
    )
    champ_ancien.pack(anchor="w", padx=20, pady=(5, 10))

    ctk.CTkLabel(
        mdp_frame,
        text="Nouveau mot de passe"
    ).pack(anchor="w", padx=20)

    champ_nouveau = ctk.CTkEntry(
        mdp_frame,
        width=350,
        show="*"
    )
    champ_nouveau.pack(anchor="w", padx=20, pady=(5, 10))

    ctk.CTkLabel(
        mdp_frame,
        text="Confirmer le nouveau mot de passe"
    ).pack(anchor="w", padx=20)

    champ_confirmation = ctk.CTkEntry(
        mdp_frame,
        width=350,
        show="*"
    )
    champ_confirmation.pack(anchor="w", padx=20, pady=(5, 15))

    def changer_mot_de_passe():

        ancien = champ_ancien.get()
        nouveau = champ_nouveau.get()
        confirmation = champ_confirmation.get()

        if not ancien or not nouveau or not confirmation:
            messagebox.showwarning(
                "Champs obligatoires",
                "Veuillez remplir tous les champs."
            )
            return

        if len(nouveau) < 8:
            messagebox.showwarning(
                "Mot de passe invalide",
                "Le nouveau mot de passe doit contenir au moins 8 caractères."
            )
            return

        if nouveau != confirmation:
            messagebox.showerror(
                "Erreur",
                "Les deux nouveaux mots de passe ne correspondent pas."
            )
            return

        try:
            with Session(engine) as session:
                utilisateur = session.get(
                    Utilisateur,
                    utilisateur_connecte.id_utilisateur
                )

                if utilisateur is None:
                    raise ValueError("Utilisateur introuvable.")

                utilisateur.changer_mot_de_passe(
                    session,
                    ancien,
                    nouveau
                )

            champ_ancien.delete(0, "end")
            champ_nouveau.delete(0, "end")
            champ_confirmation.delete(0, "end")

            messagebox.showinfo(
                "Succès",
                "Votre mot de passe a été modifié."
            )

        except (ValueError, PermissionError) as erreur:
            messagebox.showerror("Erreur", str(erreur))

    ctk.CTkButton(
        mdp_frame,
        text="Changer le mot de passe",
        command=changer_mot_de_passe
    ).pack(anchor="w", padx=20, pady=(0, 20))
