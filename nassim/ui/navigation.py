class Navigator:
    def __init__(self):
        self.ecrans = {}
        self.courant = None

    def register(self, nom, titre):
        self.ecrans[nom] = titre

    def show_screen(self, nom):
        if nom not in self.ecrans:
            raise ValueError(f"Écran inconnu : {nom}")
        self.courant = nom
        return self.ecrans[nom]