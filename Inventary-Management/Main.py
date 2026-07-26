from abc import ABC, abstractmethod

class Product(ABC):
    Catalog = [[101, 'Biscuit', 20, 200],
               [102, 'ColdDrink', 50, 100],
               [103, 'Noodle', 25, 100]]
    # each row: [id, name, quantity, price]

    @abstractmethod
    def SellStock(self):
        pass

    @abstractmethod
    def RestockItem(self):
        pass

    @abstractmethod
    def ReportStock(self):
        pass


class Sell(Product):
    def __init__(self, product_id=None, quantity=None):
        self.product_id = product_id
        self.quantity = quantity
        self.SellStock()

    def SellStock(self):
        for row in Product.Catalog:
            if row[0] == self.product_id:
                if row[2] < self.quantity:
                    print(f"Not enough stock for {row[1]}. Only {row[2]} left.")
                else:
                    row[2] -= self.quantity
                    print(f"Sold {self.quantity} of {row[1]}. Remaining: {row[2]}")
                return
        print("Product ID not found.")

    def RestockItem(self):
        pass

    def ReportStock(self):
        pass


class Restock(Product):
    def __init__(self, product_id=None, quantity=None):
        self.product_id = product_id
        self.quantity = quantity
        self.RestockItem()

    def RestockItem(self):
        for row in Product.Catalog:
            if row[0] == self.product_id:
                row[2] += self.quantity
                print(f"Restocked {self.quantity} of {row[1]}. New quantity: {row[2]}")
                return
        print("Product ID not found.")

    def SellStock(self):
        pass

    def ReportStock(self):
        pass


class Report(Product):
    def __init__(self):
        self.ReportStock()

    def ReportStock(self):
        print("\nID   Name        Quantity   Price")
        for row in Product.Catalog:
            print(f"{row[0]:<5}{row[1]:<12}{row[2]:<11}{row[3]}")

    def SellStock(self):
        pass

    def RestockItem(self):
        pass


while True:
    print("----------------------")
    print("\n 1. Add Stock")
    print("\n 2. Sell Stock")
    print("\n 3. ReStock")
    print("\n 4. Report")
    print("\n 5. Exit")
    print("----------------------")
    Choice = int(input("\n Enter The Number to Perform Operation: "))

    if Choice == 1:
        print("Add Stock not implemented yet.")
    elif Choice == 2:
        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter Quantity to Sell: "))
        obj = Sell(product_id=pid, quantity=qty)
    elif Choice == 3:
        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter Quantity to Restock: "))
        obj = Restock(product_id=pid, quantity=qty)
    elif Choice == 4:
        obj = Report()
    elif Choice == 5:
        print("Exiting program.")
        break
    else:
        print("Invalid choice, try again.")