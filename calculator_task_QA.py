# add function:
def add():
    num1 = int(input("Enter First Number: "))
    num2 = int(input("Enter Second Number: "))
    return num1 + num2
# subtract function:
def subtract():
    num1 = int(input("Enter First Number: "))
    num2 = int(input("Enter First Number: "))
    return num1 - num2
# multiply function:
def multiply():
    num1 = int(input("Enter First Number: "))
    num2 = int(input("Enter First Number: "))
    return num1 * num2
# division function:
def division():
    num1 = int(input("Enter First Number: "))
    num2 = int(input("Enter First Number: "))
    return num1 / num2
# welcome massage + function of user choice
def calculator():
    print("WELCOME TO MY CALCULATOR!!")
    choice = int(input("Select yours operator: \n1-ADD\n2-SUBTRACTION\n3-MULTIPLICATION\n4-DIVISION\n5-EXIT\nYour Choice: "))
    while (choice != 5):
        if choice == 1:
            print("You choose Add")
            print(f"Result = {add()}")
        elif choice == 2:
            print("You choose Subtract")
            print(f"Result = {subtract()}")
        elif choice == 3:
            print("You choose Multiply")
            print(f"Result = {multiply()}")
        elif choice == 4:
            print("You choose Divide")
            print(f"Result = {division()}")
        choice = int(input("Select yours operator: \n1-ADD\n2-SUBTRACTION\n3-MULTIPLICATION\n4-DIVISION\n5-EXIT\nYour Choice: "))

calculator()

