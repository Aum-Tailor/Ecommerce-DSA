
from data_structures.hash_table import HashTable
from models.cart import Cart
from modules.history import CartHistory


class CartManager:
    def __init__(self):
        self.carts = HashTable()
        self.histories = HashTable()

    def create_cart(self, customer_id):
        if self.carts.search(customer_id) is not None:
            return False

        cart = Cart(customer_id)
        history = CartHistory()

        self.carts.insert(customer_id, cart)
        self.histories.insert(customer_id, history)

        return True

    def get_cart(self, customer_id):
        return self.carts.search(customer_id)

    def get_history(self, customer_id):
        return self.histories.search(customer_id)

    def add_to_cart(self, customer_id, product_id, quantity=1):
        cart = self.get_cart(customer_id)
        history = self.get_history(customer_id)

        if cart is None or quantity <= 0:
            return False

        old_quantity = cart.get_quantity(product_id) or 0
        new_quantity = old_quantity + quantity

        if cart.add_item(product_id, quantity):
            history.record_action(
                product_id, old_quantity, new_quantity
            )
            return True

        return False

    def remove_from_cart(self, customer_id, product_id):
        cart = self.get_cart(customer_id)
        history = self.get_history(customer_id)

        if cart is None or history is None:
            return False

        old_quantity = cart.get_quantity(product_id)

        if old_quantity is None:
            return False

        if cart.remove_item(product_id):
            history.record_action(product_id, old_quantity, 0)
            return True

        return False

    def update_cart_quantity(self, customer_id, product_id, quantity):
        cart = self.get_cart(customer_id)
        history = self.get_history(customer_id)

        if cart is None or history is None:
            return False

        old_quantity = cart.get_quantity(product_id)

        if old_quantity is None or quantity <= 0:
            return False

        if cart.update_quantity(product_id, quantity):
            history.record_action(
                product_id, old_quantity, quantity
            )
            return True

        return False

    def _apply_quantity(self, cart, product_id, quantity):
        if quantity == 0:
            cart.remove_item(product_id)
        else:
            current_quantity = cart.get_quantity(product_id)

            if current_quantity is None:
                cart.add_item(product_id, quantity)
            else:
                cart.update_quantity(product_id, quantity)

    def undo(self, customer_id):
        cart = self.get_cart(customer_id)
        history = self.get_history(customer_id)

        if cart is None or history is None:
            return False

        action = history.undo()

        if action is None:
            return False

        self._apply_quantity(
            cart,
            action["product_id"],
            action["old_quantity"]
        )

        return True

    def redo(self, customer_id):
        cart = self.get_cart(customer_id)
        history = self.get_history(customer_id)

        if cart is None or history is None:
            return False

        action = history.redo()

        if action is None:
            return False

        self._apply_quantity(
            cart,
            action["product_id"],
            action["new_quantity"]
        )

        return True

    def remove_cart(self, customer_id):
        self.histories.delete(customer_id)
        return self.carts.delete(customer_id)

    def get_cart_count(self):
        return self.carts.size
