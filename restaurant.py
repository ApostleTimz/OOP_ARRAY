"""
task1.
create a class that has restaurant. the restaurant should have four tables. Each table should have a menu with four items(food)
you will place an order then the order will take in your table number and the food item you want to order.
implement a method that will add and remove orders for your table.
"""
class Restaurant:
    def __init__(self, name, tables, menu, orders=None):
        self.name = name
        self.tables = tables 
        self.menu = menu
        self.orders = orders if orders is not None else {}

    def place_order(self, table_number, food_item):
        if table_number not in self.tables:
            print(f"Table {table_number} does not exist.")
        if food_item not in self.menu:
            print(f"{food_item} is not on the menu.")
        if table_number not in self.orders:
            self.orders[table_number] = []
        self.orders[table_number].append(food_item)
        print(f"Order placed: {food_item} for Table {table_number}.")

    def remove_order(self, table_number, food_item):
        if table_number not in self.orders:
            print(f"No orders found for Table {table_number}.")
        if food_item not in self.orders[table_number]:
            print(f"{food_item} is not in the order list for Table {table_number}.")
        else:
            self.orders[table_number].remove(food_item)
            print(f"Order removed: {food_item} from Table {table_number}.")
    def get_orders(self, table_number):
        print(self.orders.get(table_number, []))

class Table:
    def __init__(self, table_number):
        self.table_number = table_number
        self.current_orders = []
    def add_order(self, food_item):
        self.current_orders.append(food_item)
    def remove_order(self, food_item):
        if food_item in self.current_orders:
            self.current_orders.remove(food_item)
        else:
            print(f"{food_item} not found in current orders.")  
    def get_orders(self):
        return self.current_orders
    def clear_orders(self):
        self.current_orders = []
    
    
menu =["Rice", "Yam", "Potatoes", "Fish"]
tables = [1, 2, 3, 4]
restaurant = Restaurant("My Restaurant", tables, menu)
print(restaurant.name)
print(restaurant.tables)
print(restaurant.menu)
restaurant.place_order(1, "Rice")
restaurant.place_order(2, "Fish")
restaurant.remove_order(1, "Rice")
restaurant.remove_order(2, "Yam")
restaurant.place_order(3, "Potatoes")
restaurant.place_order(4, "Yam")
print(restaurant.orders)
