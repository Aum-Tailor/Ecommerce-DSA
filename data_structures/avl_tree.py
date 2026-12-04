
class AVLNode:
    def __init__(self, price, product_id):
        self.price = price
        self.product_ids = [product_id]
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    def get_height(self, node):
        if node is None:
            return 0

        return node.height

    def get_balance(self, node):
        if node is None:
            return 0

        return self.get_height(node.left) - self.get_height(node.right)

    def update_height(self, node):
        node.height = 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def rotate_right(self, node):
        new_root = node.left
        moved_subtree = new_root.right

        new_root.right = node
        node.left = moved_subtree

        self.update_height(node)
        self.update_height(new_root)

        return new_root

    def rotate_left(self, node):
        new_root = node.right
        moved_subtree = new_root.left

        new_root.left = node
        node.right = moved_subtree

        self.update_height(node)
        self.update_height(new_root)

        return new_root

    def insert(self, price, product_id):
        self.root = self._insert(self.root, price, product_id)

    def _insert(self, node, price, product_id):
        if node is None:
            return AVLNode(price, product_id)

        if price < node.price:
            node.left = self._insert(node.left, price, product_id)

        elif price > node.price:
            node.right = self._insert(node.right, price, product_id)

        else:
            if product_id not in node.product_ids:
                node.product_ids.append(product_id)

            return node

        self.update_height(node)
        balance = self.get_balance(node)

        # Left-heavy subtree
        if balance > 1:
            if price > node.left.price:
                node.left = self.rotate_left(node.left)

            return self.rotate_right(node)

        # Right-heavy subtree
        if balance < -1:
            if price < node.right.price:
                node.right = self.rotate_right(node.right)

            return self.rotate_left(node)

        return node

    def search(self, price):
        current_node = self.root

        while current_node is not None:
            if price == current_node.price:
                return current_node.product_ids

            if price < current_node.price:
                current_node = current_node.left
            else:
                current_node = current_node.right

        return []

    def get_min_node(self, node):
        current_node = node

        while current_node.left is not None:
            current_node = current_node.left

        return current_node

    def delete(self, price, product_id):
        self.root = self._delete(self.root, price, product_id)

    def _delete(self, node, price, product_id):
        if node is None:
            return None

        if price < node.price:
            node.left = self._delete(node.left, price, product_id)

        elif price > node.price:
            node.right = self._delete(node.right, price, product_id)

        else:
            if product_id not in node.product_ids:
                return node

            # Remove only this product if other products share the price
            if len(node.product_ids) > 1:
                node.product_ids.remove(product_id)
                return node

            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            successor = self.get_min_node(node.right)

            node.price = successor.price
            node.product_ids = successor.product_ids.copy()

            node.right = self._delete_all(
                node.right, successor.price
            )

        if node is None:
            return None

        self.update_height(node)
        balance = self.get_balance(node)

        # Rebalance a left-heavy subtree
        if balance > 1:
            if self.get_balance(node.left) < 0:
                node.left = self.rotate_left(node.left)

            return self.rotate_right(node)

        # Rebalance a right-heavy subtree
        if balance < -1:
            if self.get_balance(node.right) > 0:
                node.right = self.rotate_right(node.right)

            return self.rotate_left(node)

        return node

    def _delete_all(self, node, price):
        if node is None:
            return None

        if price < node.price:
            node.left = self._delete_all(node.left, price)

        elif price > node.price:
            node.right = self._delete_all(node.right, price)

        else:
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            successor = self.get_min_node(node.right)
            node.price = successor.price
            node.product_ids = successor.product_ids.copy()
            node.right = self._delete_all(
                node.right, successor.price
            )

        self.update_height(node)
        balance = self.get_balance(node)

        if balance > 1:
            if self.get_balance(node.left) < 0:
                node.left = self.rotate_left(node.left)

            return self.rotate_right(node)

        if balance < -1:
            if self.get_balance(node.right) > 0:
                node.right = self.rotate_right(node.right)

            return self.rotate_left(node)

        return node

    def range_search(self, minimum_price, maximum_price):
        result = []
        self._range_search(
            self.root, minimum_price, maximum_price, result
        )

        return result

    def _range_search(self, node, minimum_price, maximum_price, result):
        if node is None:
            return

        if minimum_price < node.price:
            self._range_search(
                node.left, minimum_price, maximum_price, result
            )

        if minimum_price <= node.price <= maximum_price:
            result.append((node.price, node.product_ids.copy()))

        if maximum_price > node.price:
            self._range_search(
                node.right, minimum_price, maximum_price, result
            )

    def inorder(self):
        result = []
        self._inorder(self.root, result)

        return result

    def _inorder(self, node, result):
        if node is None:
            return

        self._inorder(node.left, result)
        result.append((node.price, node.product_ids.copy()))
        self._inorder(node.right, result)
