# couleurs des priorites pour l'affichage texte
COULEURS = {"P1": "red", "P2": "dark_orange", "P3": "yellow", "P4": "green"}


# renvoie la couleur du niveau, blanc si le niveau est inconnu
def couleur_priorite(niveau):
    return COULEURS.get(niveau, "white")


# construit le texte du tableau de bord a partir des stats
def texte_dashboard(donnees):
    statut = donnees["par_statut"]
    prio = donnees["par_priorite"]
    boxes = donnees["boxes"]
    cons = donnees["consultations"]
    attente = donnees["attente_moyenne"]

    # si aucun passage on affiche juste un message
    if sum(statut.values()) == 0:
        return "Aucun patient enregistré pour l'instant."

    # attente vaut None quand il n'y a pas encore de consultation
    texte_attente = "aucune donnée" if attente is None else f"{attente:.0f} min"
    return (
        f"Patients en attente : {statut['EN_ATTENTE']}\n"
        f"Patients en consultation : {statut['EN_CONSULTATION']}\n"
        f"Patients terminés : {statut['TERMINE']}\n"
        f"Priorités : P1 {prio['P1']} | P2 {prio['P2']} | P3 {prio['P3']} | P4 {prio['P4']}\n"
        f"Boxes occupés : {boxes['occupes']}/{boxes['total']}\n"
        f"Consultations terminées : {cons['terminees']} (en cours : {cons['en_cours']})\n"
        f"Attente moyenne : {texte_attente}"
    )


# meme chose mais en code hexa pour tkinter
COULEURS_TK = {"P1": "#D32F2F", "P2": "#F57C00", "P3": "#FBC02D", "P4": "#388E3C"}


# gris par defaut si le niveau est inconnu
def couleur_tk(niveau):
    return COULEURS_TK.get(niveau, "#9E9E9E")


# convertit des minutes en texte lisible (ex : 8950 -> "6 j 5 h")
def duree_lisible(minutes):
    if minutes is None:
        return "aucune donnée"
    minutes = round(minutes)
    if minutes < 60:
        return f"{minutes} min"
    # divmod donne le quotient et le reste
    heures, reste = divmod(minutes, 60)
    if heures < 24:
        # :02d pour avoir 2 chiffres (ex : 1 h 05)
        return f"{heures} h {reste:02d}"
    jours, heures = divmod(heures, 24)
    return f"{jours} j {heures} h"