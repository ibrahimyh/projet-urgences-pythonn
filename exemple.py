from file_attente import FileAttente
from box import Box, trouver_box_libre

attente = FileAttente()
attente.ajouter_passage("Passage 1", 2)

box_1 = Box(1)
box_2 = Box(2)
box_1.occuper()

boxes = [box_1, box_2]
box_disponible = trouver_box_libre(boxes)

if box_disponible is None:
    print("Aucun box libre, le passage reste en attente.")
else:
    consultation = attente.prendre_en_charge(box_disponible)
    if consultation is None:
        print("Aucune consultation démarrée, la file est inchangée.")
    else:
        print("Passage pris en charge", consultation.passage)
        print("Box utilisé", consultation.box.numero)
        consultation.terminer()
        print("Box libre après la fin", consultation.box.libre)
