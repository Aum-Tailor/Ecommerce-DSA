
from datetime import datetime


class Order:
    def __init__(self, order_id, customer_id, items, total_amount, status="Placed", created_at=None):
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items
        self.total_amount = float(total_amount)
        self.status = status
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "items": self.items,
            "total_amount": self.total_amount,
            "status": self.status,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            order_id=data["order_id"],
            customer_id=data["customer_id"],
            items=data["items"],
            total_amount=data["total_amount"],
            status=data.get("status", "Placed"),
            created_at=data.get("created_at")
        )
