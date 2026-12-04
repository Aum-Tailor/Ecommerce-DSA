
class TrieNode:
    def __init__(self):
        self.children = {}
        self.product_ids = []


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, product_name, product_id):
        current_node = self.root
        product_name = product_name.lower().strip()

        for character in product_name:
            if character not in current_node.children:
                current_node.children[character] = TrieNode()

            # Move to the node representing the current character
            current_node = current_node.children[character]

        # Store the product ID at the end of the complete product name
        if product_id not in current_node.product_ids:
            current_node.product_ids.append(product_id)

    def search_prefix(self, prefix):
        current_node = self.root
        prefix = prefix.lower().strip()

        if not prefix:
            return []

        for character in prefix:
            if character not in current_node.children:
                return []

            current_node = current_node.children[character]

        result = []
        self._collect_product_ids(current_node, result)

        return result

    def _collect_product_ids(self, current_node, result):
        result.extend(current_node.product_ids)

        for child_node in current_node.children.values():
            self._collect_product_ids(child_node, result)

    def delete(self, product_name, product_id):
        product_name = product_name.lower().strip()

        if not product_name:
            return False

        return self._delete_helper(
            self.root, product_name, product_id, 0
        )

    def _delete_helper(self, current_node, product_name, product_id, position):
        if position == len(product_name):
            if product_id in current_node.product_ids:
                current_node.product_ids.remove(product_id)
                return True

            return False

        character = product_name[position]

        if character not in current_node.children:
            return False

        child_node = current_node.children[character]

        deleted = self._delete_helper(
            child_node,
            product_name,
            product_id,
            position + 1
        )

        # Remove unused nodes while keeping shared prefixes intact
        if deleted and not child_node.children and not child_node.product_ids:
            del current_node.children[character]

        return deleted
