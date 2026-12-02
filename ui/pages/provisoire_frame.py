import tkinter as tk


def afficher_page_provisoire(parent, titre):
    for widget in parent.winfo_children():
        widget.destroy()

    page = tk.Frame(parent, bg="#F1F4F9")
    page.pack(fill="both", expand=True)

    tk.Label(
        page,
        text=titre,
        bg="#F1F4F9",
        fg="#09245B",
        font=("Arial", 23, "bold"),
    ).pack(anchor="w", padx=30, pady=25)

    tk.Label(
        page,
        text="Cette page sera branchée par son auteur.",
        bg="#F1F4F9",
        fg="#26364A",
        font=("Arial", 14),
    ).pack(anchor="w", padx=30)