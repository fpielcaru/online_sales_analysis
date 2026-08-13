from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()
manager.adauga_produs(Product("Laptop", 2500, 5))
manager.adauga_produs(Product("Mouse", 50, 10))
manager.adauga_produs(Product("Tastatura", 200, 3))
manager.adauga_produs(Product("Monitor", 800, 2))

print("Produse disponibile:")
manager.afisare_produse()
print(f"Valoare totala inventar: {manager.valoare_totala()}")

cos = Cart()
cos.adauga_in_cos(manager.produse[0], 2)
cos.adauga_in_cos(manager.produse[1], 1)
cos.adauga_in_cos(manager.produse[2], 3)

print("\nCosul tau:")
cos.afisare_cos()
print(f"Total de plata: {cos.total_cos()}")
