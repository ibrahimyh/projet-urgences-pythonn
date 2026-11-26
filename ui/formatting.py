COULEURS = {"P1": "red", "P2": "dark_orange", "P3": "yellow", "P4": "green"}


def couleur_priorite(niveau):
    return COULEURS.get(niveau, "white")  # une priorité inconnue