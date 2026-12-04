
from modules.catalog import ProductCatalog
from models.product import Product


# Initialize catalog
catalog = ProductCatalog()

print("Initial product count:", catalog.get_product_count())

print("\nTEST 1: Adding product")

new_product = Product(
    "P9999",
    "Gaming Monitor",
    "Electronics",
    15999,
    10,
    "27-inch gaming monitor"
)

result = catalog.add_product(new_product)

print("Product added:", result)
print("Product count:", catalog.get_product_count())


print("\nTEST 2: Adding duplicate product")

duplicate_product = Product(
    "P9999",
    "Another Monitor",
    "Electronics",
    12000,
    5,
    "Another gaming monitor"
)

result = catalog.add_product(duplicate_product)

print("Duplicate accepted:", result)
print("Product count:", catalog.get_product_count())

print("\nTEST 3: Searching product")

product = catalog.get_product("P9999")

if product:
    print("Found:", product.name)
    print("Price:", product.price)


print("\nTEST 4: Updating product")

updated_product = Product(
    "P9999",
    "Gaming Monitor Pro",
    "Electronics",
    18999,
    15,
    "27-inch upgraded gaming monitor"
)

result = catalog.update_product("P9999", updated_product)

print("Product updated:", result)

product = catalog.get_product("P9999")

if product:
    print("Updated name:", product.name)
    print("Updated price:", product.price)
    print("Updated stock:", product.stock)

print("\nTEST 5: Deleting product")

result = catalog.delete_product("P9999")

print("Product deleted:", result)
print("Product count:", catalog.get_product_count())

print("\nTEST 6: Searching deleted product")

product = catalog.get_product("P9999")

print("Search result:", product)

print("\nTEST 7: Final verification")

print("Final product count:", catalog.get_product_count())

remaining_product = catalog.get_product("P1001")

if remaining_product:
    print("Original product still exists:", remaining_product.name)
