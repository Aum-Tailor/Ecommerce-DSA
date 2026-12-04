
from data_structures.hash_table import HashTable
from data_structures.trie import Trie
from data_structures.avl_tree import AVLTree
from models.product import Product
from storage.json_storage import (
    load_products as load_product_records,
    save_products as save_product_records
)


class ProductCatalog:

    def __init__(self):
        self.products = HashTable()
        self.trie = Trie()
        self.price_tree = AVLTree()

        self.load_catalog()

    def load_catalog(self):
        records = load_product_records()

        for record in records:
            product = Product.from_dict(record)

            self.products.insert(product.product_id, product)
            self.trie.insert(product.name, product.product_id)
            self.price_tree.insert(product.price, product.product_id)

    def save_catalog(self):
        records = [
            product.to_dict()
            for product in self.products.values()
        ]

        save_product_records(records)

    def add_product(self, product):
        if self.products.search(product.product_id) is not None:
            return False

        self.products.insert(product.product_id, product)
        self.trie.insert(product.name, product.product_id)
        self.price_tree.insert(product.price, product.product_id)

        self.save_catalog()

        return True

    def get_product(self, product_id):
        return self.products.search(product_id)

    def update_product(self, product_id, updated_product):
        old_product = self.products.search(product_id)

        if old_product is None:
            return False

        if product_id != updated_product.product_id:
            return False

        # Remove the old name and price entries before adding the updated ones
        self.trie.delete(old_product.name, product_id)
        self.price_tree.delete(old_product.price, product_id)

        self.products.update(product_id, updated_product)
        self.trie.insert(updated_product.name, product_id)
        self.price_tree.insert(updated_product.price, product_id)

        self.save_catalog()

        return True

    def delete_product(self, product_id):
        product = self.products.search(product_id)

        if product is None:
            return False

        self.trie.delete(product.name, product_id)
        self.price_tree.delete(product.price, product_id)
        self.products.delete(product_id)

        self.save_catalog()

        return True

    def get_all_products(self):
        return self.products.values()

    def get_product_count(self):
        return self.products.size
