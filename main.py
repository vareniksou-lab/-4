def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

print("Калькулятор запущен")
print("Сложение 5 + 3 =", add(5, 3))
print("Вычитание 5 - 3 =", subtract(5, 3))

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Ошибка: деление на ноль запрещено!"

    return a / b

print("Умножение 5 * 3 =", multiply(5, 3))
print("Деление 6 / 2 =", divide(6, 2))

def power(a, b):

    return a ** b

def modulus(a, b):

    return a % b

print("Степень 2^3 =", power(2, 3))
print("Остаток от деления 10 % 3 =", modulus(10, 3))