class Product:
    def __init__(self, nume, pret, cantitate):
        self.nume = nume
        self.pret = pret
        self.cantitate = cantitate
    
    def afisare_informatii(self):
        return f"Produs: {self.nume}, Pret: {self.pret}, Cantitate: {self.cantitate}"
    
    def actualizare_cantitate(self, noua_cantitate):
        self.cantitate = noua_cantitate