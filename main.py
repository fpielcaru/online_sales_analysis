from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.adauga_produs(Product("Laptop", 2500, 5))
manager.adauga_produs(Product("Mouse", 50, 10))
manager.adauga_produs(Product("Tastatura", 200, 3))

print("Produse disponibile:")
manager.afisare_produse()
print(f"Valoare totala inventar: {manager.valoare_totala()}")