import numpy as np

# 2.1 Масиви NumPy
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print("Розмірність arr1:", arr1.shape)
print("Розмірність arr2:", arr2.shape)

# 2.2 Арифметичні операції
arr3 = np.array([1, 2, 3])
arr4 = np.array([4, 5, 6])
print("Додавання:", arr3 + arr4)
print("Множення:", arr3 * arr4)

# 2.3 Масив значень від 0 до 1 з кроком 0.1
arr_range = np.arange(0, 1.1, 0.1)
print("Масив від 0 до 1:", arr_range)

# 2.4 Скалярний добуток
dot_product = np.dot(arr3, arr4)
print("Скалярний добуток:", dot_product)