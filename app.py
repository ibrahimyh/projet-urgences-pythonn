from sqlmodel import Session, SQLModel, create_engine
from textual.app import App

from models.patient import Patient  # noqa: F401  (Passage est lié à Patient)
from ui.dashboard_screen import DashboardScreen
from ui.navigation import Navigator
from ui.statistics_screen import StatisticsScreen


class UrgencesApp(App):
    BINDINGS = [
        ("d", "afficher('dashboard')", "Tableau de bord"),
        ("s", "afficher('statistiques')", "Statistiques"),
    ]

    def __init__(self, bdd):
        super().__init__()
        self.bdd = bdd
        self.navigator = Navigator()
        self.navigator.register("dashboard", "Tableau de bord")
        self.navigator.register("statistiques", "Statistiques")
        self.ecrans = {
            "dashboard": DashboardScreen,
            "statistiques": StatisticsScreen,
        }

    def on_mount(self):
        self.title = self.navigator.show_screen("dashboard")
        self.push_screen(DashboardScreen(self.bdd))

    def action_afficher(self, nom):
        if nom == self.navigator.courant:
            return
        self.title = self.navigator.show_screen(nom)
        self.switch_screen(self.ecrans[nom](self.bdd))


def start_app():
    engine = create_engine("sqlite:///urgences.db")
    SQLModel.metadata.create_all(engine)
    with Session(engine) as bdd:
        UrgencesApp(bdd).run()


if __name__ == "__main__":
    start_app()