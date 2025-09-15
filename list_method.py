"""
Implement a custom list class.the CLASS should be ArrayList 
do not use built-in list methods but implement your own.
The class should have methods to add, remove, get, and clear items from the list.
class ArrayList:
"""

class ArrayList:
    def __init__(self):
        self.items = []
    
    def add(self, item):
        self.items.append(item)
    
    def remove(self, item):
        if item in self.items:
            self.items.remove(item)
        else:
            print(f"{item} not found in the list.")
    
    def get(self, index):
        if index < 0 or index >= len(self.items):
            print("Index out of range.")
            return None
        return self.items[index]
    

    def clear(self):
        self.items = []
    
    def size(self):
        return len(self.items)
    
    def __str__(self):
        return str(self.items)
# Example usage:
my_list = ArrayList()
my_list.add("Apple")
my_list.add("Banana")
print(my_list)  # Output: ['Apple', 'Banana']
my_list.remove("Apple")
print(my_list)  # Output: ['Banana']
my_list.add("Cherry")
print(my_list.get(1))  # Output: Cherry
print(my_list.size())  # Output: 2
my_list.clear()
print(my_list)  # Output: []

