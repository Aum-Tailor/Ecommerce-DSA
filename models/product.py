
class Product:
    def __init__(self, product_id, name, category, price, stock, description):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)
        self.description = description

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "stock": self.stock,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            product_id=data["product_id"],
            name=data["name"],
            category=data["category"],
            price=data["price"],
            stock=data["stock"],
            description=data["description"]
        )
