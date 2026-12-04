
class ProductSearch:
    def __init__(self, catalog, trie, price_tree):
        self.catalog = catalog
        self.trie = trie
        self.price_tree = price_tree

    def search_by_name(self, prefix):
        product_ids = self.trie.search_prefix(prefix)

        results = []

        for product_id in product_ids:
            product = self.catalog.get_product(product_id)

            if product is not None:
                results.append(product)

        return results

    def search_by_price(self, minimum_price, maximum_price):
        if minimum_price > maximum_price:
            return []

        price_results = self.price_tree.range_search(
            minimum_price, maximum_price
        )

        results = []

        for price, product_ids in price_results:
            for product_id in product_ids:
                product = self.catalog.get_product(product_id)

                if product is not None:
                    results.append(product)

        return results
