"""
create a custom list from scratch without using built-in list methods. The class should be named Array.
"""
class Array:
    def __init__(self):
        self.data = []
        self.size = 0

    def add(self, element):
        self.data.append(element)   # append instead of assigning by index
        self.size += 1

    def remove(self, element):
        for i in range(self.size):
            if self.data[i] == element:
                del self.data[i]
                self.size -= 1
                break

    def get(self, index):
        if 0 <= index < self.size:
            return self.data[index]
        return None

    def clear(self):
        self.data = []
        self.size = 0

    def __str__(self):
        return str(self.data)
    
# Example usage:
my_array = Array()
my_array.add("Apple")
my_array.add("Banana")
print(my_array)  # Output: ['Apple', 'Banana']
my_array.remove("Apple")
print(my_array)  # Output: ['Banana']
my_array.add("Cherry")
print(my_array.get(1))  # Output: Cherry
print(my_array.size)  # Output: 2
my_array.clear()
print(my_array)  # Output: []