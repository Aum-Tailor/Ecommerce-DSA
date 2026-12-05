
from data_structures.queue import Queue
from models.order import Order
from storage.json_storage import load_orders, save_orders


class Checkout:
    def __init__(self, catalog, cart_manager):
        self.catalog = catalog
        self.cart_manager = cart_manager
        self.order_queue = Queue()
        self.orders = load_orders()

    def _generate_order_id(self):
        highest_number = 1000

        for order in self.orders:
            order_id = order["order_id"]

            try:
                number = int(order_id.replace("ORD", ""))
                highest_number = max(highest_number, number)
            except ValueError:
                continue

        return f"ORD{highest_number + 1}"

    def checkout(self, customer_id):
        cart = self.cart_manager.get_cart(customer_id)

        if cart is None:
            return False, "Cart not found", None

        cart_items = cart.get_items()

        if not cart_items:
            return False, "Cart is empty", None

        purchased_items = []
        total_amount = 0

        # Validate the complete cart before changing any stock.
        for product_id, quantity in cart_items:
            product = self.catalog.get_product(product_id)

            if product is None:
                return False, f"Product {product_id} not found", None

            if quantity > product.stock:
                return False, f"Insufficient stock for {product.name}", None

            purchased_items.append({
                "product_id": product.product_id,
                "name": product.name,
                "category": product.category,
                "price": product.price,
                "quantity": quantity
            })

            total_amount += product.price * quantity

        order = Order(
            order_id=self._generate_order_id(),
            customer_id=customer_id,
            items=purchased_items,
            total_amount=total_amount
        )

        previous_stock = []

        for product_id, quantity in cart_items:
            product = self.catalog.get_product(product_id)
            previous_stock.append((product, product.stock))
            product.stock -= quantity

        try:
            self.catalog.save_catalog()

            updated_orders = self.orders + [order.to_dict()]
            save_orders(updated_orders)

        except Exception as error:
            for product, stock in previous_stock:
                product.stock = stock

            try:
                self.catalog.save_catalog()
            except Exception:
                pass

            return False, f"Checkout failed: {error}", None

        self.orders.append(order.to_dict())
        self.order_queue.enqueue(order)

        # Recreate the cart to clear its undo/redo history too.
        self.cart_manager.remove_cart(customer_id)
        self.cart_manager.create_cart(customer_id)

        return True, "Order placed successfully", order

    def get_next_order(self):
        return self.order_queue.dequeue()

    def get_order_count(self):
        return len(self.orders)
