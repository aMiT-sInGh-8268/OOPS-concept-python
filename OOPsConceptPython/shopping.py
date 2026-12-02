class StoreProduct :
    def __init__(self):
        self.products = {
            1: {"name": "Mobile", "price": 20000},
            2: {"name": "Laptop", "price": 50000},
            3: {"name": "Vada Pav", "price": 25},
            4: {"name": "PS 5", "price": 100000},
            5: {"name": "Graphic card", "price": 120000},
            6: {"name": "Paav Bhaji", "price": 80},
            7: {"name": "Headphones", "price": 1500},
            8: {"name": "Speaker", "price": 2500},
            9: {"name": "Samosa", "price": 30},
            10: {"name": "Paneer chilli", "price": 250}
        }

    def display_products(self):
        print("\nAvailable Products")
        for pid, product in self.products.items():
            print(
                f"{pid}. {product['name']} - ₹{product['price']}"
            )

    def add_product(self):
        product_id = int(input("Enter Product Number:"))

        if product_id in self.products:
            quantity = int(input("Enter Quantity: "))

            name = self.products[product_id]["name"]
            price = self.products[product_id]["price"]

            total = price * quantity

            print("\n-Bill ")
            print("Product Name :", name)
            print("Price        :", price)
            print("Quantity     :", quantity)
            print("Total Amount :", total)

        else:
            print("No product available")


def main():
    store = StoreProduct()

    while True:
        print("\nShopping cart")
        print("1. View Products")
        print("2. Buy Product")
        print("3. Exit")

        choice = int(input("Enter Choice: "))

        if choice == 1:
            store.display_products()

        elif choice == 2:
            store.display_products()
            store.add_product()

        elif choice == 3:
            print("Thank You for Shopping!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()