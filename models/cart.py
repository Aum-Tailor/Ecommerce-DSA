
from data_structures.hash_table import HashTable


class Cart:
    def __init__(self, customer_id):
        self.customer_id = customer_id
        self.items = HashTable()

    def add_item(self, product_id, quantity=1):
        if quantity <= 0:
            return False

        current_quantity = self.items.search(product_id)

        if current_quantity is None:
            self.items.insert(product_id, quantity)
        else:
            self.items.update(
                product_id,
                current_quantity + quantity
            )

        return True

    def remove_item(self, product_id):
        return self.items.delete(product_id)

    def update_quantity(self, product_id, quantity):
        if quantity <= 0:
            return False

        if self.items.search(product_id) is None:
            return False

        return self.items.update(product_id, quantity)

    def get_quantity(self, product_id):
        return self.items.search(product_id)

    def get_items(self):
        return self.items.entries()

    def get_item_count(self):
        return self.items.size

    def clear_cart(self):
        self.items = HashTable()
