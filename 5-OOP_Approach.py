class Array:
    def __init__(self):
        self.arr = []

    # Insertions in array
    def insert_at_end (self, value):
        self.arr.append(value)
        print (f"{value} added successfully")

    def insert_at (self, index, value):
        self.arr.insert(index, value)
        print (f"{value} successfully added at {index}")

    # Deletions in array
    def delete_at_end (self, index):
        self.arr.pop(index)
        print (f"Item deleted successfully")

    def delete_by_value (self, value):
        self.arr.remove(value)
        print (f"{value} deleted successfully")

    # Searching in array
    def linear_search (self, key):
        for i in range(len(self.arr)):
            if self.arr[i] == key:
                print(f"{key} is at index {i}")
                found = True
                break
        if not found:
            print("not found")

    def binary_search (self, key):
        low = 0
        high = len(self.arr) - 1

        while low <= high:
            mid = (low + high) // 2
            if self.arr[mid] == key:
                print(f"Found at {mid}")
                break
            elif self.arr[mid] < key:
                mid = mid + 1
            else:
                mid = mid - 1
    
    # Printing an array
    def display (self):
        print(f"Your Array is {self.arr}")

arr1 = Array()
arr1.insert_at(0, 2)
arr1.insert_at(1, 4)
arr1.insert_at(2, 6)
arr1.insert_at(3, 8)
arr1.display()
arr1.delete_at_end(2)
arr1.display()
arr1.delete_by_value(4)
arr1.display()
arr1.linear_search(6)
arr1.binary_search(4)