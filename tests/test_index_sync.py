
from modules.catalog import ProductCatalog
from models.product import Product

catalog = ProductCatalog()

test_product = Product(
    "P9999",
    "Temporary Test Monitor",
    "Electronics",
    98765,
    10,
    "Temporary product for testing"
)

print("TEST 1: Add product")

print("Added:", catalog.add_product(test_product))
print("Trie:", catalog.trie.search_prefix("temporary"))
print("AVL:", catalog.price_tree.search(98765))


print("\nTEST 2: Update product")

updated_product = Product(
    "P9999",
    "Updated Test Monitor",
    "Electronics",
    87654,
    15,
    "Updated temporary product"
)

print("Updated:", catalog.update_product("P9999", updated_product))
print("Old name:", catalog.trie.search_prefix("temporary"))
print("New name:", catalog.trie.search_prefix("updated"))
print("Old price:", catalog.price_tree.search(98765))
print("New price:", catalog.price_tree.search(87654))


print("\nTEST 3: Delete product")

print("Deleted:", catalog.delete_product("P9999"))
print("Trie:", catalog.trie.search_prefix("updated"))
print("AVL:", catalog.price_tree.search(87654))


print("\nTEST 4: Final verification")

print("Product exists:", catalog.get_product("P9999"))
print("Total products:", catalog.get_product_count())
