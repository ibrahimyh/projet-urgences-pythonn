import tkinter as tk


def afficher_page_file_attente(parent):
    for element in parent.winfo_children():
        element.destroy()

    page = tk.Frame(parent, bg="#F1F4F9")
    page.pack(fill="both", expand=True)

    titre = tk.Label(
        page,
        text="File d'attente",
        bg="#F1F4F9",
        fg="#09245B",
        font=("Arial", 23, "bold")
    )
    titre.pack(anchor="w", padx=30, pady=25)
