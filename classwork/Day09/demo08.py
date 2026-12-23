#Function

#Parameter less function

def greet():
    print("Hello, welcome to the program!")

#greet()

#Function with parameters

def greet_user(name):
    print(f"Hello, {name}! Welcome to the program!")

#greet_user("Aditya")

#function stored in a variable

def add_numbers(num1, num2):
    return num1 + num2

addition = add_numbers(10, 20)
print(f"The addition of two numbers is: {addition}")