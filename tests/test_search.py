
from modules.catalog import ProductCatalog
from modules.search import ProductSearch

catalog = ProductCatalog()

search = ProductSearch(
    catalog,
    catalog.trie,
    catalog.price_tree
)

print("TEST 1: Search products by name prefix - wire")
results = search.search_by_name("wire")

for product in results:
    print(product.product_id, product.name, product.price)

print("\nTEST 2: Search products by name prefix - smart")
results = search.search_by_name("smart")

for product in results:
    print(product.product_id, product.name, product.price)

print("\nTEST 3: Search products by price range - 1000 to 5000")
results = search.search_by_price(1000, 5000)

for product in results:
    print(product.product_id, product.name, product.price)

print("\nTEST 4: Invalid price range - 5000 to 1000")
print(search.search_by_price(5000, 1000))

print("\nTEST 5: Search for non-existing product prefix")
print(search.search_by_name("xyz"))
