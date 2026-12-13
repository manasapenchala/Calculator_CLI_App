def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
#main program
def calculator():
    print("calculator")
    print("select operation:")
    print("1. add")
    print("2. subtract")
    print("3. multiply")
    print("4. divide")
    choice = input("Enter choice(1/2/3/4): ")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    if choice == '1':
        print(f"the result is: {add(num1,num2)}")
    elif choice == '2':
        print(f"the result is: {subtract(num1,num2)}")
    elif choice == '3':
        print(f"the result is: {multiply(num1,num2)}")
    elif choice == '4':
        print(f"the result is: {divide(num1,num2)}")
    else:
        print("Invalid input")
calculator()