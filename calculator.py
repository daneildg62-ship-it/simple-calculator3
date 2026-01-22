def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


while True:
    print("Welcome! This is mini-calculator")
    operation =str(input("Enter the operation you want to perform (+, -, *, /): "))
    num1=float(input("Enter first number: "))
    num2=float(input("Enter second number: "))
    if operation == '+':
        print(f"{num1} + {num2} = {add(num1, num2)}")
    elif operation == '-':
        print(f"{num1} - {num2} = {subtract(num1, num2)}")
    elif operation == '*':
        print(f"{num1} * {num2} = {multiply(num1, num2)}")
    elif operation == '/':
        try:
            print(f"{num1} / {num2} = {divide(num1, num2)}")
        except ValueError as e:
            print(e)
    else:
        print("Invalid operation. Please try again.")
    quit = input("Do you want to quit? (y/n): ")
    if quit.lower() == 'y':
        print("Thank you for using the mini-calculator. Goodbye!")
        break