import numpy as np
import matplotlib.pyplot as plt

# 3.1 Графік y = x^2
x = np.linspace(-10, 10, 200)
y1 = x**2

plt.figure(figsize=(8,5))
plt.plot(x, y1, label="y = x^2")

# 3.2 Додати заголовки
plt.xlabel("x")
plt.ylabel("y")
plt.title("Графік y = x^2")

# 3.3 Декілька кривих y = x^2 і y = x^3
y2 = x**3
plt.plot(x, y2, label="y = x^3", color="red")
plt.legend()
plt.show()

# 3.4 Гістограма випадкових значень
random_values = np.random.randn(1000)
plt.hist(random_values, bins=20, color="skyblue", edgecolor="black")
plt.title("Гістограма випадкових значень")
plt.show()