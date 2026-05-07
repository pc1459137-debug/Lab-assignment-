#Dataset: Student Marks (Real-Life Example)
import numpy as np

data = np.array([
    [78, 85, 69],
    [88, 76, 90],
    [92, 81, 77]
])

print("Dataset:\n", data)

# 1. Perform All Matrix Operations
print("Transpose:\n", data.T)
print("Matrix Addition:\n", data + data)
print("Matrix Subtraction:\n", data - 10)
print("Matrix Multiplication:\n", np.dot(data, data.T))

# 2. Horizontal and Vertical Stacking
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print("Horizontal Stack:\n", np.hstack((a, b)))
print("Vertical Stack:\n", np.vstack((a, b)))

# 3. Custom Sequence Generation
print("Arange:", np.arange(1, 11))
print("Linspace:", np.linspace(1, 10, 5))
print("Logspace:", np.logspace(1, 3, 4))

# 4. Arithmetic, Statistical & Mathematical Operations
print("Sum:", np.sum(data))
print("Mean:", np.mean(data))
print("Max:", np.max(data))
print("Min:", np.min(data))
print("Standard Deviation:", np.std(data))

print("Square Root:\n", np.sqrt(data))
print("Power:\n", np.power(data, 2))

# 5. Bitwise Operators
x = np.array([5, 3])
y = np.array([2, 1])

print("Bitwise AND:", np.bitwise_and(x, y))
print("Bitwise OR:", np.bitwise_or(x, y))
print("Bitwise XOR:", np.bitwise_xor(x, y))

# 6. Copying and Viewing Arrays
original = np.array([10, 20, 30])
view_arr = original.view()
copy_arr = original.copy()

original[0] = 100

print("Original:", original)
print("View:", view_arr)
print("Copy:", copy_arr)

# 7. Data Stacking, Searching, Sorting, Counting
arr = np.array([10, 20, 10, 30, 40])

# Searching
print("Index of 30:", np.where(arr == 30))

# Sorting
print("Sorted Array:", np.sort(arr))

# Counting
print("Count of 10:", np.count_nonzero(arr == 10))

# Unique values
print("Unique Elements:", np.unique(arr))

# 8. Broadcasting
matrix = np.array([[1, 2, 3], [4, 5, 6]])
scalar = 10

print("Broadcasting Result:\n", matrix + scalar)
