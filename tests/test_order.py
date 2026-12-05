
from models.order import Order

items = [
    {
        "product_id": "P1001",
        "name": "Wireless Mouse",
        "price": 500,
        "quantity": 2
    },
    {
        "product_id": "P1002",
        "name": "Keyboard",
        "price": 1000,
        "quantity": 1
    }
]

order = Order(
    order_id="ORD1001",
    customer_id="C1001",
    items=items,
    total_amount=2000
)

print("TEST 1: Order details")
print(order.to_dict())

print("\nTEST 2: Convert dictionary back to Order")
loaded_order = Order.from_dict(order.to_dict())

print(loaded_order.order_id)
print(loaded_order.customer_id)
print(loaded_order.total_amount)
print(loaded_order.status)
print(loaded_order.created_at)
