# Linear Search
arr = [2, 4, 6, 8, 10, 12]
key = 5
found = False

for i in range(len(arr)):
    if arr[i] == key:
        print(f"{key} is at index {i}")
        found = True
        break

if not found:
    print("not found")

# Binary Search

arr = [2, 4, 5, 6, 8, 9, 12, 13]
key = 8

low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2
    if arr[mid] == key:
        print(f"Found at {mid}")
        break
    elif arr[mid] < key:
        mid = mid + 1
    else:
        mid = mid - 1