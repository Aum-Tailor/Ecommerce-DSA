
from modules.cart_manager import CartManager

manager = CartManager()
manager.create_cart("C1001")

print("TEST 1: Add product")
manager.add_to_cart("C1001", "P1001", 2)
print("Quantity:", manager.get_cart("C1001").get_quantity("P1001"))

print("\nTEST 2: Add more quantity")
manager.add_to_cart("C1001", "P1001", 3)
print("Quantity:", manager.get_cart("C1001").get_quantity("P1001"))

print("\nTEST 3: Undo")
print("Undo successful:", manager.undo("C1001"))
print("Quantity:", manager.get_cart("C1001").get_quantity("P1001"))

print("\nTEST 4: Redo")
print("Redo successful:", manager.redo("C1001"))
print("Quantity:", manager.get_cart("C1001").get_quantity("P1001"))

print("\nTEST 5: Update quantity and undo")
manager.update_cart_quantity("C1001", "P1001", 10)
print("Updated quantity:", manager.get_cart("C1001").get_quantity("P1001"))

manager.undo("C1001")
print("After undo:", manager.get_cart("C1001").get_quantity("P1001"))

print("\nTEST 6: Remove product and undo")
manager.remove_from_cart("C1001", "P1001")
print("After removal:", manager.get_cart("C1001").get_quantity("P1001"))

manager.undo("C1001")
print("After undo:", manager.get_cart("C1001").get_quantity("P1001"))

print("\nTEST 7: Undo when history is empty")
while manager.undo("C1001"):
    pass

print("Undo empty history:", manager.undo("C1001"))
print("Final quantity:", manager.get_cart("C1001").get_quantity("P1001"))
