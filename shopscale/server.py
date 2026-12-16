
import re
from dataclasses import replace
from threading import RLock


class ServerNode:

    def __init__(self, name):

        self.name = name
        self.products = {}
        self.index = {}
        self.active = True
        self.lock = RLock()

    def add_product(self, product):

        with self.lock:

            stored_product = replace(product)

            self.products[product.product_id] = stored_product

            words = re.findall(
                r"\w+",
                f"{product.name} {product.category}".lower()
            )

            for word in words:

                if word not in self.index:
                    self.index[word] = set()

                self.index[word].add(product.product_id)

    def search_ids(self, query):

        words = re.findall(r"\w+", query.lower())

        if not words:
            return set()

        with self.lock:

            matching_ids = None

            for word in words:

                word_ids = self.index.get(word, set())

                if matching_ids is None:
                    matching_ids = set(word_ids)

                else:
                    matching_ids.intersection_update(word_ids)

                if not matching_ids:
                    return set()

            return matching_ids or set()

    def get_product(self, product_id):

        with self.lock:

            product = self.products.get(product_id)

            if product is None:
                return None

            return replace(product)

    def set_stock(self, product_id, quantity):

        with self.lock:

            if product_id in self.products:
                self.products[product_id].stock = quantity

    def adjust_stock(self, product_id, quantity):

        with self.lock:

            if product_id in self.products:
                self.products[product_id].stock += quantity

    def set_status(self, status):

        with self.lock:
            self.active = status
