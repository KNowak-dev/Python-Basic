
class Manager:
    def __init__(self):

        self.orders = {}
    
    def add_object(self, object_: str, qty_: int):
        from collections import Counter

        if object_ not in self.orders.keys():
            self.orders[object_] = qty_
        else:
            self.orders[object_] += qty_

        return self.orders

class Order:
    def __init__(self, manager_: Manager):
        self.manager = manager_

    def sell_product(self, product_: str, quantity_: int, price_: float):

        if product_ not in self.manager.orders:
            return f"Produktu {product_} nie ma w magazynie."

        if self.manager.orders[product_] < quantity_:
            return f"Nie ma wystarczającej ilości {product_} na magazynie"
        
        self.manager.orders[product_] -= 1

        return f"Sprzedano {quantity_} szt. produktu {product_}. Na magazynie pozostało {self.manager.orders[product_]} szt."
    
magazyn = Manager()

print(magazyn.add_object("Telewizor", 1))
print(magazyn.add_object("Drukarka", 1))
print(magazyn.add_object("Laptop", 2))
print(magazyn.add_object("Telewizor", 4))

order = Order(magazyn)

print(order.sell_product("Telewizor", 1, 1500))
print(order.sell_product("Drukarka", 1, 200))
print(order.sell_product("Laptop", 3, 3500))