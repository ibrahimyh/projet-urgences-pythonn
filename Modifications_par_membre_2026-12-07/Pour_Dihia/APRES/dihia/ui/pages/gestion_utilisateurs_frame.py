
from tkinter import messagebox

import customtkinter as ctk
from sqlmodel import Session

from dihia.database.database import engine
from dihia.models.utilisateur import Utilisateur


def afficher_page_gestion_utilisateurs(parent, utilisateur_connecte):

    # Vérification des droits
    if not utilisateur_connecte.est_admin():
        messagebox.showerror(
            "Accès refusé",
            "Seul un administrateur peut gérer les utilisateurs."
        )
        return

    page = ctk.CTkFrame(
        parent,
        fg_color="#F1F4F9",
        corner_radius=0
    )
    page.pack(fill="both", expand=True, padx=25, pady=20)

    # En-tête
    titre = ctk.CTkLabel(
        page,
        text="Gestion des utilisateurs",
        font=("Arial", 24, "bold"),
        text_color="#09245B"
    )
    titre.pack(anchor="w", pady=(10, 5))

    description = ctk.CTkLabel(
        page,
        text="Consulter et gérer les comptes du personnel",
        font=("Arial", 14),
        text_color="#64748B"
    )
    description.pack(anchor="w", pady=(0, 15))

    # Barre des actions
    barre_actions = ctk.CTkFrame(page, fg_color="transparent")
    barre_actions.pack(fill="x", pady=(0, 15))

    # Tableau
    tableau = ctk.CTkScrollableFrame(
        page,
        fg_color="white",
        corner_radius=12
    )
    tableau.pack(fill="both", expand=True)

    def actualiser():
        for widget in tableau.winfo_children():
            widget.destroy()

        with Session(engine) as session:
            utilisateurs = Utilisateur.lister(session)

        if not utilisateurs:
            ctk.CTkLabel(
                tableau,
                text="Aucun utilisateur enregistré."
            ).pack(pady=30)
            return

        entete = ctk.CTkFrame(tableau, fg_color="#E8F4FD")
        entete.pack(fill="x", padx=8, pady=8)

        colonnes = [
            ("Nom", 90),
            ("Prénom", 90),
            ("E-mail", 160),
            ("Rôle", 80),
            ("État", 80),
            ("Actions", 300)
        ]

        for nom, largeur in colonnes:
            ctk.CTkLabel(
                entete,
                text=nom,
                width=largeur,
                font=("Arial", 12, "bold"),
                text_color="#09245B"
            ).pack(side="left", padx=3, pady=12)

        for u in utilisateurs:
            ligne = ctk.CTkFrame(tableau, fg_color="#F8FAFC")
            ligne.pack(fill="x", padx=8, pady=4)

            valeurs = [
                (u.nom, 90),
                (u.prenom, 90),
                (u.email, 160),
                (u.role, 80),
                ("Actif" if u.actif else "Désactivé", 80)
            ]

            for valeur, largeur in valeurs:
                ctk.CTkLabel(
                    ligne,
                    text=str(valeur),
                    width=largeur,
                    text_color="#26364A"
                ).pack(side="left", padx=3, pady=12)

            zone_boutons = ctk.CTkFrame(
                ligne,
                fg_color="transparent",
                width=300
            )
            zone_boutons.pack(side="left", padx=3)

            ctk.CTkButton(
                zone_boutons,
                text="Modifier",
                width=65,
                command=lambda identifiant=u.id_utilisateur:
                    ouvrir_modification(identifiant)
            ).pack(side="left", padx=2)

            ctk.CTkButton(
                zone_boutons,
                text="Activer" if not u.actif else "Désactiver",
                width=80,
                fg_color="#D97706",
                hover_color="#B45309",
                command=lambda identifiant=u.id_utilisateur:
                    changer_etat(identifiant)
            ).pack(side="left", padx=2)

            ctk.CTkButton(
                zone_boutons,
                text="Supprimer",
                width=70,
                fg_color="#DC2626",
                hover_color="#B91C1C",
                command=lambda identifiant=u.id_utilisateur:
                    supprimer(identifiant)
            ).pack(side="left", padx=2)

            ctk.CTkButton(
                zone_boutons,
                text="Mdp",
                width=45,
                fg_color="#64748B",
                hover_color="#475569",
                command=lambda identifiant=u.id_utilisateur:
                    ouvrir_reinitialisation(identifiant)
            ).pack(side="left", padx=2)

    # Ajouter un utilisateur
    def ouvrir_ajout():

        fenetre = ctk.CTkToplevel(page)
        fenetre.title("Ajouter un utilisateur")
        fenetre.geometry("400x450")
        fenetre.grab_set()

        ctk.CTkLabel(
            fenetre, text="Ajouter un compte",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        champ_nom = ctk.CTkEntry(fenetre, placeholder_text="Nom")
        champ_nom.pack(pady=8, padx=25, fill="x")

        champ_prenom = ctk.CTkEntry(fenetre, placeholder_text="Prénom")
        champ_prenom.pack(pady=8, padx=25, fill="x")

        champ_email = ctk.CTkEntry(fenetre, placeholder_text="E-mail")
        champ_email.pack(pady=8, padx=25, fill="x")

        champ_mdp = ctk.CTkEntry(
            fenetre,
            placeholder_text="Mot de passe",
            show="*"
        )
        champ_mdp.pack(pady=8, padx=25, fill="x")

        def enregistrer():
            try:
                nouvel_utilisateur = Utilisateur(
                    nom=champ_nom.get().strip(),
                    prenom=champ_prenom.get().strip(),
                    email=champ_email.get().strip()
                )

                with Session(engine) as session:
                    nouvel_utilisateur.ajouter_utilisateur(
                        session,
                        champ_mdp.get(),
                        utilisateur_connecte
                    )

                messagebox.showinfo(
                    "Succès",
                    "Le compte a été créé."
                )
                fenetre.destroy()
                actualiser()

            except (ValueError, PermissionError) as erreur:
                messagebox.showerror("Erreur", str(erreur))

        ctk.CTkButton(
            fenetre,
            text="Enregistrer",
            command=enregistrer
        ).pack(pady=20)

    # Modifier les informations
    def ouvrir_modification(identifiant):

        with Session(engine) as session:
            utilisateur = Utilisateur.obtenir(session, identifiant)

            if utilisateur is None:
                messagebox.showerror("Erreur", "Utilisateur introuvable.")
                return

            nom_initial = utilisateur.nom
            prenom_initial = utilisateur.prenom
            email_initial = utilisateur.email

        fenetre = ctk.CTkToplevel(page)
        fenetre.title("Modifier un utilisateur")
        fenetre.geometry("400x350")
        fenetre.grab_set()

        ctk.CTkLabel(
            fenetre,
            text="Modifier les informations",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        champ_nom = ctk.CTkEntry(fenetre, placeholder_text="Nom")
        champ_nom.insert(0, nom_initial)
        champ_nom.pack(pady=8, padx=25, fill="x")

        champ_prenom = ctk.CTkEntry(fenetre, placeholder_text="Prénom")
        champ_prenom.insert(0, prenom_initial)
        champ_prenom.pack(pady=8, padx=25, fill="x")

        champ_email = ctk.CTkEntry(fenetre, placeholder_text="E-mail")
        champ_email.insert(0, email_initial)
        champ_email.pack(pady=8, padx=25, fill="x")

        def enregistrer():
            try:
                with Session(engine) as session:
                    utilisateur = Utilisateur.obtenir(session, identifiant)

                    utilisateur.nom = champ_nom.get().strip()
                    utilisateur.prenom = champ_prenom.get().strip()
                    utilisateur.email = champ_email.get().strip()

                    utilisateur.modifier_utilisateur(
                        session,
                        utilisateur_connecte
                    )

                messagebox.showinfo("Succès", "Utilisateur modifié.")
                fenetre.destroy()
                actualiser()

            except (ValueError, PermissionError) as erreur:
                messagebox.showerror("Erreur", str(erreur))

        ctk.CTkButton(
            fenetre,
            text="Enregistrer",
            command=enregistrer
        ).pack(pady=20)

    # Activer / désactiver
    def changer_etat(identifiant):

        try:
            with Session(engine) as session:
                utilisateur = Utilisateur.obtenir(session, identifiant)

                if utilisateur is None:
                    raise ValueError("Utilisateur introuvable.")

                if utilisateur.actif:
                    confirmation = messagebox.askyesno(
                        "Désactiver",
                        "Voulez-vous désactiver ce compte ?"
                    )
                    if not confirmation:
                        return

                    utilisateur.desactiver(
                        session,
                        utilisateur_connecte
                    )
                else:
                    utilisateur.activer(
                        session,
                        utilisateur_connecte
                    )

            messagebox.showinfo("Succès", "État du compte modifié.")
            actualiser()

        except (ValueError, PermissionError) as erreur:
            messagebox.showerror("Erreur", str(erreur))

    # Supprimer
    def supprimer(identifiant):

        confirmation = messagebox.askyesno(
            "Confirmation",
            "Voulez-vous vraiment supprimer ce compte ?"
        )

        if not confirmation:
            return

        try:
            with Session(engine) as session:
                utilisateur = Utilisateur.obtenir(session, identifiant)

                if utilisateur is None:
                    raise ValueError("Utilisateur introuvable.")

                utilisateur.supprimer_utilisateur(
                    session,
                    utilisateur_connecte
                )

            messagebox.showinfo("Succès", "Compte supprimé.")
            actualiser()

        except (ValueError, PermissionError) as erreur:
            messagebox.showerror("Erreur", str(erreur))

    # Réinitialiser le mot de passe
    def ouvrir_reinitialisation(identifiant):

        fenetre = ctk.CTkToplevel(page)
        fenetre.title("Réinitialiser le mot de passe")
        fenetre.geometry("400x250")
        fenetre.grab_set()

        ctk.CTkLabel(
            fenetre,
            text="Nouveau mot de passe",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        champ_mdp = ctk.CTkEntry(
            fenetre,
            placeholder_text="Nouveau mot de passe",
            show="*"
        )
        champ_mdp.pack(padx=25, pady=10, fill="x")

        def enregistrer():
            try:
                with Session(engine) as session:
                    utilisateur = Utilisateur.obtenir(session, identifiant)

                    if utilisateur is None:
                        raise ValueError("Utilisateur introuvable.")

                    utilisateur.reinitialiser_mot_de_passe(
                        session,
                        champ_mdp.get(),
                        utilisateur_connecte
                    )

                messagebox.showinfo(
                    "Succès",
                    "Mot de passe réinitialisé."
                )
                fenetre.destroy()

            except (ValueError, PermissionError) as erreur:
                messagebox.showerror("Erreur", str(erreur))

        ctk.CTkButton(
            fenetre,
            text="Réinitialiser",
            command=enregistrer
        ).pack(pady=15)

    # Boutons de la barre d'actions
    ctk.CTkButton(
        barre_actions,
        text="+ Ajouter un utilisateur",
        fg_color="#09245B",
        command=ouvrir_ajout
    ).pack(side="left", padx=5)

    ctk.CTkButton(
        barre_actions,
        text="Actualiser",
        fg_color="#64748B",
        command=actualiser
    ).pack(side="left", padx=5)

    actualiser()

    return page
