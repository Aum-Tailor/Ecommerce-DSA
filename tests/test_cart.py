
from models.cart import Cart

cart = Cart("C1001")

print("TEST 1: Add products")
print(cart.add_item("P1001", 2))
print(cart.add_item("P1005", 1))
print("Cart items:", cart.get_items())

print("\nTEST 2: Add quantity to existing product")
cart.add_item("P1001", 3)
print("P1001 quantity:", cart.get_quantity("P1001"))

print("\nTEST 3: Update quantity")
print(cart.update_quantity("P1005", 4))
print("P1005 quantity:", cart.get_quantity("P1005"))

print("\nTEST 4: Invalid quantity")
print(cart.add_item("P1010", 0))
print(cart.update_quantity("P1001", -2))

print("\nTEST 5: Remove product")
print(cart.remove_item("P1005"))
print("Cart items:", cart.get_items())

print("\nTEST 6: Cart count")
print("Total distinct products:", cart.get_item_count())

print("\nTEST 7: Clear cart")
cart.clear_cart()
print("Cart items:", cart.get_items())
print("Cart count:", cart.get_item_count())
