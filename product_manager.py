class ProductManager:
    def __init__(self):
        self.produse = []
    
    def adauga_produs(self, produs):
        self.produse.append(produs)
    
    def afisare_produse(self):
        for produs in self.produse:
            print(produs.afisare_informatii())
    
    def valoare_totala(self):
        return sum(p.pret * p.cantitate for p in self.produse)
    
    def sterge_produs(self, nume):
        self.produse = [p for p in self.produse if p.nume != nume]
