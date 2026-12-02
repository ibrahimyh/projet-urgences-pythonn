from sqlalchemy.exc import SQLAlchemyError
from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Footer, Header, Static

from services.statistics import refresh_dashboard


class DashboardScreen(Screen):
    def __init__(self, bdd):
        super().__init__()
        self.bdd = bdd

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(id="resume")
        yield Footer()

    def on_mount(self):
        self.actualiser()
        self.set_interval(2, self.actualiser)

    def actualiser(self):
        zone = self.query_one("#resume", Static)
        try:
            donnees = refresh_dashboard(self.bdd)
        except SQLAlchemyError as erreur:
            zone.update(f"Base de données indisponible : {erreur}")
            return

        statut = donnees["par_statut"]
        prio = donnees["par_priorite"]
        boxes = donnees["boxes"]
        cons = donnees["consultations"]
        attente = donnees["attente_moyenne"]
        if sum(statut.values()) == 0:
            zone.update("Aucun patient enregistré pour l'instant.")
            return

        texte_attente = "aucune donnée" if attente is None else f"{attente:.0f} min"
        texte = (
            f"Patients en attente : {statut['EN_ATTENTE']}\n"
            f"Patients en consultation : {statut['EN_CONSULTATION']}\n"
            f"Patients terminés : {statut['TERMINE']}\n"
            f"Priorités : P1 {prio['P1']} | P2 {prio['P2']} | P3 {prio['P3']} | P4 {prio['P4']}\n"
            f"Boxes occupés : {boxes['occupes']}/{boxes['total']}\n"
            f"Consultations terminées : {cons['terminees']} (en cours : {cons['en_cours']})\n"
            f"Attente moyenne : {texte_attente}"
        )
        zone.update(texte)