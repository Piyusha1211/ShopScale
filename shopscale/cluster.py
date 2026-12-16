
from threading import Lock, Thread
from statistics import mean
from time import perf_counter

from shopscale.cache import LRUCache
from shopscale.server import ServerNode


class DistributedCluster:

    def __init__(self):

        self.nodes = [
            ServerNode("Node-A"),
            ServerNode("Node-B"),
            ServerNode("Node-C")
        ]

        self.cache = LRUCache(capacity=5)

        self.primary_for = {}
        self.next_primary = 0

        self.sales_history = {}
        self.inventory_lock = Lock()

    # 1. DISTRIBUTE AND REPLICATE PRODUCTS

    def add_product(self, product):

        primary_index = self.next_primary % len(self.nodes)

        replica_index = (
            primary_index + 1
        ) % len(self.nodes)

        primary = self.nodes[primary_index]
        replica = self.nodes[replica_index]

        primary.add_product(product)
        replica.add_product(product)

        self.primary_for[product.product_id] = primary.name

        self.next_primary += 1

        self.cache.clear()

    # 2. SEARCH PRODUCTS

    def search(self, query, use_cache=True):

        query = query.strip().lower()

        if not query:
            return []

        if use_cache:

            cached_results = self.cache.get(query)

            if cached_results is not None:
                return cached_results

        matching_ids = set()

        for node in self.nodes:

            if node.active:
                matching_ids.update(node.search_ids(query))

        results = []

        for product_id in sorted(matching_ids):

            for node in self.nodes:

                if node.active:

                    product = node.get_product(product_id)

                    if product is not None:
                        results.append(product)
                        break

        if use_cache:
            self.cache.put(query, results)

        return results

    # 3. GET INVENTORY

    def get_inventory(self, product_id):

        for node in self.nodes:

            if node.active:

                product = node.get_product(product_id)

                if product is not None:
                    return product.stock

        return None

    # 4. PURCHASE PRODUCT SAFELY

    def purchase(self, product_id, quantity):

        if quantity <= 0:
            return False

        with self.inventory_lock:

            active_copies = []

            for node in self.nodes:

                if node.active:

                    product = node.get_product(product_id)

                    if product is not None:
                        active_copies.append(node)

            if not active_copies:
                return False

            product = active_copies[0].get_product(product_id)

            if product.stock < quantity:
                return False

            new_stock = product.stock - quantity

            # Update every available replica.
            for node in active_copies:
                node.set_stock(product_id, new_stock)

            self.sales_history.setdefault(
                product_id, []
            ).append(quantity)

            self.cache.clear()

            return True

    # 5. SIMULATE SERVER FAILURE AND RECOVERY

    def set_node_status(self, node_name, status):

        selected_node = None

        for node in self.nodes:

            if node.name == node_name:
                selected_node = node
                break

        if selected_node is None:
            return False

        selected_node.set_status(status)

        # Synchronize the recovered node from
        # another active replica.

        if status:

            for product_id in list(selected_node.products):

                for other_node in self.nodes:

                    if other_node is selected_node:
                        continue

                    if other_node.active:

                        product = other_node.get_product(
                            product_id
                        )

                        if product is not None:

                            selected_node.set_stock(
                                product_id,
                                product.stock
                            )

                            break

        self.cache.clear()

        return True

    # 6. THREADING AND CONCURRENT CUSTOMERS

    def concurrent_demo(self):

        product_id = "P999"

        # Reset the demo product to 10 units.
        for node in self.nodes:

            if product_id in node.products:
                node.set_stock(product_id, 10)

        self.sales_history[product_id] = []
        self.cache.clear()

        results = []
        results_lock = Lock()

        def customer_request(customer_id):

            success = self.purchase(product_id, 2)

            with results_lock:
                results.append((customer_id, success))

        threads = []

        for customer_id in range(1, 9):

            thread = Thread(
                target=customer_request,
                args=(customer_id,)
            )

            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        successful = sum(
            1 for _, success in results if success
        )

        failed = len(results) - successful

        print("\n--- CONCURRENT CUSTOMER DEMO ---")

        print("Total customers:", len(results))
        print("Successful purchases:", successful)
        print("Failed purchases:", failed)
        print("Initial stock: 10")
        print("Final stock:", self.get_inventory(product_id))

    # 7. BASIC DEMAND PREDICTION

    def predict_demand(self, product_id):

        history = self.sales_history.get(product_id, [])

        if not history:
            print("No sales history available.")
            return

        recent_sales = history[-5:]

        predicted = mean(recent_sales)

        print("\n--- DEMAND PREDICTION ---")
        print("Product ID:", product_id)
        print("Recent sales:", recent_sales)
        print("Average demand per purchase event:",
              round(predicted, 2))

    # 8. PERFORMANCE BENCHMARK

    def benchmark(self, query="laptop"):

        repetitions = 1000

        self.cache.clear()

        start = perf_counter()

        for _ in range(repetitions):
            self.search(query, use_cache=False)

        uncached_time = perf_counter() - start

        self.cache.clear()

        # Prime the cache.
        self.search(query, use_cache=True)

        start = perf_counter()

        for _ in range(repetitions):
            self.search(query, use_cache=True)

        cached_time = perf_counter() - start

        print("\n--- PERFORMANCE BENCHMARK ---")

        print("Search term:", query)
        print("Repetitions:", repetitions)

        print(
            "Uncached total time:",
            round(uncached_time * 1000, 3),
            "ms"
        )

        print(
            "Cached total time:",
            round(cached_time * 1000, 3),
            "ms"
        )

        if cached_time > 0:

            improvement = (
                uncached_time / cached_time
            )

            print(
                "Relative speed ratio:",
                round(improvement, 2),
                "x"
            )

        print(
            "Note: Results depend on your computer "
            "and workload."
        )
