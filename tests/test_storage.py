from storage.json_storage import load_json

# Load product records
products = load_json("products.json")

print("Total products:", len(products))

# Display first product
if products:
    print("First product:", products[0]["name"])
    print("Price:", products[0]["price"])
else:
    print("No products found.")