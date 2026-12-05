
import tempfile
from pathlib import Path
from unittest.mock import patch

from models.product import Product
from modules.cart_manager import CartManager
from modules.checkout import Checkout
from data_structures.hash_table import HashTable


class TestCatalog:
    def __init__(self):
        self.products = HashTable()

        self.products.insert(
            "P1001",
            Product("P1001", "Wireless Mouse", "Electronics", 500, 10, "Test mouse")
        )

        self.products.insert(
            "P1002",
            Product("P1002", "Keyboard", "Electronics", 1000, 5, "Test keyboard")
        )

    def get_product(self, product_id):
        return self.products.search(product_id)

    def save_catalog(self):
        pass


def run_tests():
    catalog = TestCatalog()
    cart_manager = CartManager()
    cart_manager.create_cart("C1001")

    with tempfile.TemporaryDirectory() as temp_dir:
        orders_file = Path(temp_dir) / "orders.json"

        with patch("modules.checkout.load_orders", return_value=[]), \
             patch("modules.checkout.save_orders", side_effect=lambda orders: orders_file.write_text(
                 __import__("json").dumps(orders)
             )):
            
            checkout = Checkout(catalog, cart_manager)

            print("TEST 1: Successful checkout")
            cart_manager.add_to_cart("C1001", "P1001", 2)

            success, message, order = checkout.checkout("C1001")

            print(success, message)
            print(order.to_dict() if order else None)
            print("Remaining stock:", catalog.get_product("P1001").stock)

            print("\nTEST 2: Empty cart")
            success, message, order = checkout.checkout("C1001")
            print(success, message)

            print("\nTEST 3: Insufficient stock")
            cart_manager.add_to_cart("C1001", "P1002", 10)

            success, message, order = checkout.checkout("C1001")
            print(success, message)
            print("Remaining stock:", catalog.get_product("P1002").stock)

            print("\nTEST 4: Order persistence")
            print(orders_file.exists())
            print(len(__import__("json").loads(orders_file.read_text())))


if __name__ == "__main__":
    run_tests()
