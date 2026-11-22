class Box:
    def __init__(self, numero):
        self.numero = numero
        self.libre = True

    def occuper(self):
        if self.libre:
            self.libre = False
            return True
        return False

    def liberer(self):
        self.libre = True

def trouver_box_libre(boxes):
    for box in boxes:
        if box.libre:
            return box
    return None
