from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Footer, Header, Static

from services.statistics import count_by_priority
from ui.formatting import couleur_priorite


class StatisticsScreen(Screen):
    def __init__(self, bdd):
        super().__init__()
        self.bdd = bdd

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(id="stats")
        yield Footer()

    def on_mount(self):
        self.actualiser()
        self.set_interval(2, self.actualiser)

    def actualiser(self):
        repartition = count_by_priority(self.bdd)
        lignes = ["Répartition par priorité", ""]
        for niveau, nombre in repartition.items():
            couleur = couleur_priorite(niveau)
            lignes.append(f"[{couleur}]{niveau} {'█' * nombre} {nombre}[/]")
        self.query_one("#stats", Static).update("\n".join(lignes))