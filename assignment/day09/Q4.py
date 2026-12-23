def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b if b != 0 else None
    return addition, subtraction, multiplication, division


add, sub, mul, div = calculate(10, 5)
print(add, sub, mul, div)