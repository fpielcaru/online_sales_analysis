from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()
manager.adauga_produs(Product("Laptop ASUS", 2700, 5))
manager.adauga_produs(Product("Mouse Logitech", 60, 10))
manager.adauga_produs(Product("Tastatura Razer", 250, 3))

cos = Cart()
cos.adauga_in_cos(manager.produse[0], 2)
cos.adauga_in_cos(manager.produse[1], 1)

print("\nCosul tau:")
cos.afisare_cos()
print(f"Total de plata: {cos.total_cos()}")