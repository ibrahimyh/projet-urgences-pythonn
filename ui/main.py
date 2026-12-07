import tkinter as tk

from ui.component.sidebar import creer_sidebar
from ui.pages.patients_frame import afficher_page_patients

fenetre = tk.Tk()#créer la fenetre principale du code 
creer_sidebar(fenetre)
fenetre.title("Gestion des urgences hospitalieres")

fenetre.geometry("1200x750")
fenetre.configure(bg="#F1F4F9")
titre = tk.Label(fenetre,text="Bienvenue dans UrgenceFlow",font=("Arial", 22, "bold"),bg="#F1F4F9",fg="#09245B")
titre.pack(pady=10)


#main area
main_area = tk.Frame(fenetre, bg="#F1F4F9")
main_area.pack(side="right", fill="both", expand=True)
afficher_page_patients(main_area)

fenetre.mainloop()#une loop qui permet à la fenetre tkinter de rester ouverte 