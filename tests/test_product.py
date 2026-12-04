from models.product import Product

product = Product(
    "P1001",
    "Wireless Headphones",
    "Electronics",
    2499,
    25,
    "Bluetooth wireless headphones"
)

print(product.name)
print(product.price)

product_data = product.to_dict()
print(product_data)

new_product = Product.from_dict(product_data)
print(new_product.name)