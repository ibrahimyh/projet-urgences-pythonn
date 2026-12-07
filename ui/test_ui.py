import customtkinter as ctk

import repositories.database
from ui.pages.triage_page import afficher_page_triage

fenetre = ctk.CTk()
fenetre.geometry("1000x700")
afficher_page_triage(fenetre, 4, fenetre.destroy)
fenetre.mainloop()