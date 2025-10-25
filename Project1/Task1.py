# 1.1 Створення змінних різних типів
integer_var = 10
float_var = 3.14
string_var = "Hello, Python!"
list_var = [1, 2, 3, 4, 5]
dict_var = {"name": "Anna", "age": 22}

print(integer_var, float_var, string_var)
print(list_var)
print(dict_var)

# 1.2 Умовний оператор (парне/непарне)
number = 7
if number % 2 == 0:
    print(f"{number} є парним")
else:
    print(f"{number} є непарним")

# 1.3 Цикли
# for
for item in list_var:
    print(f"Елемент списку: {item}")

# while
counter = 0
while counter < 5:
    print(f"Поточний лічильник: {counter}")
    counter += 1

# 1.4 Функція
def my_function(x):
    print(f"Вхідне значення: {x}")
    return x + 1

result = my_function(10)
print(f"Результат функції: {result}")