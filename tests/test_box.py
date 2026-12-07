import unittest
from sqlmodel import Session

from base_donnees import creer_moteur, creer_tables
from box import Box


class TestBox(unittest.TestCase):
    def test_enregistrer_et_retrouver(self):
        moteur = creer_moteur(":memory:")
        self.addCleanup(moteur.dispose)
        creer_tables(moteur)

        with Session(moteur) as session:
            box = Box(3, libre=False)
            box.enregistrer(session)

        with Session(moteur) as session:
            box = Box.obtenir(session, 3)
            self.assertIsNotNone(box)
            self.assertEqual(box.numero, 3)
            self.assertFalse(box.libre)
