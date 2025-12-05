# Simple Sorting
arr = [2, 4, 1, 7, 4, 8, 2]
arr.sort()
print(arr)

# Bubble Sort
arr = [2, 4, 7, 3, 1, 9, 5]
for i in range(len(arr)):
    for j in range(len(arr) - 1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
print(arr)