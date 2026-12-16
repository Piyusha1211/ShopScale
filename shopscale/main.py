
from shopscale.product import Product
from shopscale.cluster import DistributedCluster


def load_products(cluster):

    products = [

        Product("P101", "Laptop", "Electronics", 55000, 15),
        Product("P102", "Smartphone", "Electronics", 25000, 20),
        Product("P103", "Wireless Mouse", "Electronics", 799, 30),
        Product("P104", "Mechanical Keyboard", "Electronics", 2499, 18),
        Product("P105", "Wireless Headphones", "Electronics", 1999, 25),
        Product("P106", "Smart Watch", "Electronics", 3999, 12),

        Product("P107", "Running Shoes", "Fashion", 2999, 20),
        Product("P108", "Cotton T Shirt", "Fashion", 699, 35),
        Product("P109", "Backpack", "Fashion", 1499, 14),

        Product("P110", "Coffee Maker", "Home", 3499, 10),
        Product("P111", "Table Lamp", "Home", 999, 16),
        Product("P112", "Air Purifier", "Home", 8999, 8),

        Product("P999", "Demo Test Product", "Testing", 100, 10)
    ]

    for product in products:
        cluster.add_product(product)


def display_menu():

    print("\n================================")
    print("          SHOP SCALE")
    print(" Distributed E-commerce System")
    print("================================")

    print("1. Search Products")
    print("2. Purchase Product")
    print("3. Check Inventory")
    print("4. Simulate Server Failure")
    print("5. Restore Server")
    print("6. Run Concurrent Customer Demo")
    print("7. Predict Product Demand")
    print("8. Performance Benchmark")
    print("9. View Cache Statistics")
    print("10. View Server Status")
    print("0. Exit")

    print("================================")


def main():

    cluster = DistributedCluster()

    load_products(cluster)

    print("\nWelcome to ShopScale!")
    print("Distributed Product Search and Inventory System")

    while True:

        display_menu()

        choice = input("\nEnter your choice: ").strip()

        # 1. SEARCH PRODUCTS

        if choice == "1":

            query = input("Enter product name/category: ")

            results = cluster.search(query)

            print("\n--- SEARCH RESULTS ---")

            if results:

                for product in results:
                    print(product.display())

            else:
                print("No matching products found.")

        # 2. PURCHASE PRODUCT

        elif choice == "2":

            product_id = input("Enter product ID: ").strip()

            try:
                quantity = int(input("Enter quantity: "))

                success = cluster.purchase(
                    product_id, quantity
                )

                if success:
                    print("Purchase successful!")

                else:
                    print(
                        "Purchase failed. Check product ID, "
                        "stock or server availability."
                    )

            except ValueError:
                print("Please enter a valid quantity.")

        # 3. CHECK INVENTORY

        elif choice == "3":

            product_id = input("Enter product ID: ").strip()

            stock = cluster.get_inventory(product_id)

            if stock is None:
                print("Product unavailable.")

            else:
                print("Available stock:", stock)

        # 4. SERVER FAILURE

        elif choice == "4":

            node_name = input(
                "Enter server name (Node-A/Node-B/Node-C): "
            ).strip()

            if cluster.set_node_status(node_name, False):
                print(node_name, "is now OFFLINE.")

            else:
                print("Invalid server name.")

        # 5. RESTORE SERVER

        elif choice == "5":

            node_name = input(
                "Enter server name (Node-A/Node-B/Node-C): "
            ).strip()

            if cluster.set_node_status(node_name, True):
                print(node_name, "has been RESTORED.")

            else:
                print("Invalid server name.")

        # 6. CONCURRENT CUSTOMERS

        elif choice == "6":

            cluster.concurrent_demo()

        # 7. DEMAND PREDICTION

        elif choice == "7":

            product_id = input("Enter product ID: ").strip()

            cluster.predict_demand(product_id)

        # 8. BENCHMARK

        elif choice == "8":

            query = input(
                "Enter search term (default laptop): "
            ).strip()

            if not query:
                query = "laptop"

            cluster.benchmark(query)

        # 9. CACHE STATISTICS

        elif choice == "9":

            cluster.cache.show_stats()

        # 10. SERVER STATUS

        elif choice == "10":

            print("\n--- SERVER STATUS ---")

            for node in cluster.nodes:

                status = "ONLINE" if node.active else "OFFLINE"

                print(node.name, ":", status)

        # 0. EXIT

        elif choice == "0":

            print("Thank you for using ShopScale!")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
