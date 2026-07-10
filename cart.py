class Cart:
    def __init__(self):
        self.cart_items = []
    
    def adauga_in_cos(self, produs, cantitate=1):
        self.cart_items.append((produs, cantitate))
    
    def total_cos(self):
        return sum(p.pret * cant for p, cant in self.cart_items)
    
    def afisare_cos(self):
        for produs, cant in self.cart_items:
            print(f"{produs.nume} x{cant} = {produs.pret * cant}")