
from collections import OrderedDict


class LRUCache:

    def __init__(self, capacity=5):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.hits = 0
        self.misses = 0

    def get(self, key):

        if key not in self.cache:
            self.misses += 1
            return None

        self.cache.move_to_end(key)
        self.hits += 1

        return self.cache[key]

    def put(self, key, value):

        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

    def clear(self):
        self.cache.clear()

    def show_stats(self):

        print("\n--- CACHE STATISTICS ---")
        print("Cache hits:", self.hits)
        print("Cache misses:", self.misses)
        print("Cache entries:", len(self.cache))
        print("Cache capacity:", self.capacity)