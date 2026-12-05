
import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.catalog import ProductCatalog
from modules.search import ProductSearch
from modules.cart_manager import CartManager
from modules.checkout import Checkout
from modules.activity_logs import ActivityLogs


st.set_page_config(
    page_title="E-Commerce Store",
    page_icon="🛒",
    layout="wide"
)


@st.cache_resource
def load_application():
    catalog = ProductCatalog()

    search = ProductSearch(
        catalog,
        catalog.trie,
        catalog.price_tree
    )

    return catalog, search


def initialize_application(catalog):
    if "cart_manager" not in st.session_state:
        st.session_state.cart_manager = CartManager()
        st.session_state.customer_id = "C1001"
        st.session_state.cart_manager.create_cart("C1001")

    if "activity_logs" not in st.session_state:
        st.session_state.activity_logs = ActivityLogs()

    if "checkout" not in st.session_state:
        st.session_state.checkout = Checkout(
            catalog,
            st.session_state.cart_manager
        )

    if "last_checkout_message" not in st.session_state:
        st.session_state.last_checkout_message = None


def log_activity(action, details):
    st.session_state.activity_logs.log_activity(
        action,
        details
    )


def show_dashboard(catalog):
    st.header("Dashboard")

    products = catalog.get_all_products()

    checkout = st.session_state.checkout
    logs = st.session_state.activity_logs

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Products",
        catalog.get_product_count()
    )

    col2.metric(
        "Available Stock",
        sum(product.stock for product in products)
    )

    col3.metric(
        "Total Orders",
        checkout.get_order_count()
    )

    col4.metric(
        "Activity Logs",
        logs.get_log_count()
    )

    st.divider()

    st.subheader("Product Categories")

    category_counts = {}

    for product in products:
        category_counts[product.category] = (
            category_counts.get(product.category, 0) + 1
        )

    for category, count in category_counts.items():
        st.write(f"**{category}:** {count} products")


def show_products(catalog, search):
    st.header("Product Catalog")

    products = catalog.get_all_products()

    if not products:
        st.warning("No products available.")
        return

    categories = sorted(
        set(product.category for product in products)
    )

    min_price = min(product.price for product in products)
    max_price = max(product.price for product in products)

    search_query = st.text_input(
        "Search products",
        placeholder="Enter product name..."
    )

    selected_category = st.selectbox(
        "Filter by category",
        ["All Categories"] + categories
    )

    price_range = st.slider(
        "Filter by price",
        min_value=float(min_price),
        max_value=float(max_price),
        value=(float(min_price), float(max_price))
    )

    if search_query.strip():
        filtered_products = search.search_by_name(search_query)
    else:
        filtered_products = products

    price_results = search.search_by_price(
        price_range[0],
        price_range[1]
    )

    price_ids = {
        product.product_id for product in price_results
    }

    filtered_products = [
        product for product in filtered_products
        if product.product_id in price_ids
    ]

    if selected_category != "All Categories":
        filtered_products = [
            product for product in filtered_products
            if product.category == selected_category
        ]

    st.divider()
    st.write(f"**{len(filtered_products)} products found**")

    columns = st.columns(3)

    for index, product in enumerate(filtered_products):
        with columns[index % 3]:
            with st.container(border=True):
                st.subheader(product.name)
                st.caption(product.product_id)

                st.write(f"Category: {product.category}")
                st.write(f"Price: ₹{product.price:,.2f}")
                st.write(f"Available stock: {product.stock}")
                st.write(product.description)

                quantity = st.number_input(
                    "Quantity",
                    min_value=1,
                    max_value=max(1, product.stock),
                    value=1,
                    step=1,
                    key=f"quantity_{product.product_id}",
                    disabled=product.stock <= 0
                )

                if st.button(
                    "Add to Cart",
                    key=f"add_{product.product_id}",
                    disabled=product.stock <= 0,
                    use_container_width=True
                ):
                    customer_id = st.session_state.customer_id
                    manager = st.session_state.cart_manager
                    cart = manager.get_cart(customer_id)

                    current_quantity = (
                        cart.get_quantity(product.product_id) or 0
                    )

                    if current_quantity + quantity > product.stock:
                        st.error(
                            "Requested quantity exceeds available stock."
                        )
                    else:
                        manager.add_to_cart(
                            customer_id,
                            product.product_id,
                            quantity
                        )

                        log_activity(
                            "CART_UPDATED",
                            f"Customer {customer_id} added {product.name}"
                        )

                        st.success(f"{product.name} added to cart.")
                        st.rerun()


def show_cart(catalog):
    st.header("Shopping Cart")

    if st.session_state.last_checkout_message:
        st.success(st.session_state.last_checkout_message)
        st.session_state.last_checkout_message = None

    customer_id = st.session_state.customer_id
    manager = st.session_state.cart_manager

    cart = manager.get_cart(customer_id)

    if cart is None or cart.get_item_count() == 0:
        st.info("Your shopping cart is empty.")
        return

    products = catalog.get_all_products()

    product_lookup = {
        product.product_id: product
        for product in products
    }

    total = 0

    for product_id, quantity in cart.get_items():
        product = product_lookup.get(product_id)

        if product is None:
            continue

        subtotal = product.price * quantity
        total += subtotal

        with st.container(border=True):
            col1, col2, col3 = st.columns([3, 2, 1])

            with col1:
                st.subheader(product.name)
                st.caption(product_id)
                st.write(f"₹{product.price:,.2f} each")

            with col2:
                new_quantity = st.number_input(
                    "Quantity",
                    min_value=1,
                    max_value=max(1, product.stock),
                    value=quantity,
                    key=f"cart_quantity_{product_id}"
                )

                if st.button(
                    "Update",
                    key=f"update_{product_id}"
                ):
                    if new_quantity > product.stock:
                        st.error(
                            "Quantity exceeds available stock."
                        )
                    elif new_quantity != quantity:
                        manager.update_cart_quantity(
                            customer_id,
                            product_id,
                            new_quantity
                        )

                        log_activity(
                            "CART_UPDATED",
                            f"Customer {customer_id} updated {product.name}"
                        )

                        st.rerun()

            with col3:
                st.write("Subtotal")
                st.write(f"₹{subtotal:,.2f}")

                if st.button(
                    "Remove",
                    key=f"remove_{product_id}"
                ):
                    manager.remove_from_cart(
                        customer_id,
                        product_id
                    )

                    log_activity(
                        "CART_UPDATED",
                        f"Customer {customer_id} removed {product.name}"
                    )

                    st.rerun()

    st.divider()

    st.subheader(f"Total: ₹{total:,.2f}")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Undo", use_container_width=True):
            if manager.undo(customer_id):
                log_activity(
                    "CART_UNDO",
                    f"Customer {customer_id} reverted a cart action"
                )
                st.rerun()
            else:
                st.warning("Nothing to undo.")

    with col2:
        if st.button("Redo", use_container_width=True):
            if manager.redo(customer_id):
                log_activity(
                    "CART_REDO",
                    f"Customer {customer_id} restored a cart action"
                )
                st.rerun()
            else:
                st.warning("Nothing to redo.")

    st.divider()

    st.subheader("Checkout")

    if st.button(
        "Place Order",
        type="primary",
        use_container_width=True
    ):
        success, message, order = st.session_state.checkout.checkout(
            customer_id
        )

        if success:
            log_activity(
                "ORDER_PLACED",
                f"Order {order.order_id} placed by {customer_id}"
            )

            st.session_state.last_checkout_message = (
                f"Order {order.order_id} placed successfully! "
                f"Total: ₹{order.total_amount:,.2f}"
            )

            st.rerun()
        else:
            st.error(message)


def show_order_history():
    st.header("Order History")

    orders = st.session_state.checkout.orders

    if not orders:
        st.info("No orders have been placed yet.")
        return

    st.write(f"**Total Orders: {len(orders)}**")

    for order in reversed(orders):
        with st.container(border=True):
            st.subheader(order["order_id"])

            col1, col2, col3 = st.columns(3)

            col1.write(f"Customer: {order['customer_id']}")
            col2.write(f"Date: {order['created_at']}")
            col3.write(f"Status: {order['status']}")

            st.write(f"**Total: ₹{order['total_amount']:,.2f}**")

            with st.expander("View purchased items"):
                for item in order["items"]:
                    subtotal = item["price"] * item["quantity"]

                    st.write(
                        f"{item['name']} × {item['quantity']} "
                        f"— ₹{subtotal:,.2f}"
                    )


def show_activity_logs():
    st.header("Activity Logs")

    logs = st.session_state.activity_logs.get_all_logs()

    col1, col2 = st.columns(2)

    col1.metric("Total Activities", len(logs))
    col2.metric(
        "Maximum Capacity",
        st.session_state.activity_logs.logs.capacity
    )

    if not logs:
        st.info("No activities recorded yet.")
        return

    st.subheader("Recent Activities")

    for log in reversed(logs):
        with st.container(border=True):
            st.write(f"**{log['action']}**")
            st.caption(log["timestamp"])
            st.write(log["details"])


def main():
    catalog, search = load_application()

    initialize_application(catalog)

    st.title("🛒 E-Commerce Store")

    st.caption(
        "A Python-based E-Commerce Application "
        "using Data Structures and Algorithms"
    )

    st.sidebar.title("Navigation")

    selected_page = st.sidebar.radio(
        "Go to",
        [
            "Dashboard",
            "Products",
            "Shopping Cart",
            "Order History",
            "Activity Logs"
        ]
    )

    cart = st.session_state.cart_manager.get_cart(
        st.session_state.customer_id
    )

    st.sidebar.metric(
        "Cart Items",
        cart.get_item_count()
    )

    if selected_page == "Dashboard":
        show_dashboard(catalog)

    elif selected_page == "Products":
        show_products(catalog, search)

    elif selected_page == "Shopping Cart":
        show_cart(catalog)

    elif selected_page == "Order History":
        show_order_history()

    elif selected_page == "Activity Logs":
        show_activity_logs()


if __name__ == "__main__":
    main()
