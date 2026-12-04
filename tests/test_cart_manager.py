
from modules.cart_manager import CartManager

manager = CartManager()

print("TEST 1: Create customer carts")
print(manager.create_cart("C1001"))
print(manager.create_cart("C1002"))
print("Total carts:", manager.get_cart_count())

print("\nTEST 2: Prevent duplicate carts")
print(manager.create_cart("C1001"))
print("Total carts:", manager.get_cart_count())

print("\nTEST 3: Add products to different carts")
print(manager.add_to_cart("C1001", "P1001", 2))
print(manager.add_to_cart("C1001", "P1005", 1))
print(manager.add_to_cart("C1002", "P1003", 3))

print("\nTEST 4: Check cart contents")
cart1 = manager.get_cart("C1001")
cart2 = manager.get_cart("C1002")

print("C1001 P1001 quantity:", cart1.get_quantity("P1001"))
print("C1002 P1003 quantity:", cart2.get_quantity("P1003"))

print("\nTEST 5: Update cart quantity")
print(manager.update_cart_quantity("C1001", "P1001", 5))
print("Updated quantity:", cart1.get_quantity("P1001"))

print("\nTEST 6: Remove product from cart")
print(manager.remove_from_cart("C1001", "P1005"))
print("P1005 quantity:", cart1.get_quantity("P1005"))

print("\nTEST 7: Handle non-existing customer")
print(manager.add_to_cart("C9999", "P1001", 1))

print("\nTEST 8: Remove customer cart")
print(manager.remove_cart("C1002"))
print("Total carts:", manager.get_cart_count())
print("C1002 cart:", manager.get_cart("C1002"))
