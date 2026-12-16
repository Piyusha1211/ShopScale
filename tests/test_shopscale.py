
import unittest

from shopscale.cluster import DistributedCluster
from shopscale.product import Product


class TestShopScale(unittest.TestCase):

    def setUp(self):

        self.cluster = DistributedCluster()

        self.cluster.add_product(
            Product(
                "P101",
                "Wireless Mouse",
                "Electronics",
                799,
                10
            )
        )

    def test_product_search(self):

        results = self.cluster.search("wireless")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].product_id, "P101")

    def test_purchase(self):

        result = self.cluster.purchase("P101", 3)

        self.assertTrue(result)
        self.assertEqual(
            self.cluster.get_inventory("P101"), 7
        )

    def test_insufficient_stock(self):

        result = self.cluster.purchase("P101", 20)

        self.assertFalse(result)

        self.assertEqual(
            self.cluster.get_inventory("P101"), 10
        )

    def test_server_failure(self):

        self.cluster.set_node_status("Node-A", False)

        results = self.cluster.search("wireless")

        self.assertEqual(len(results), 1)

    def test_invalid_quantity(self):

        result = self.cluster.purchase("P101", -2)

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
