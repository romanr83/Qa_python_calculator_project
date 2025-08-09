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
#import math
import math
# cos fancction:
def cos_trigo():
print("calculating trignometric ratio value")
while True:
    degree=int(input("enter degree valie"))
    cos_trigo=math.cos(radian)
    print("cos_trigo",degree,"is equal to",cos_trigo())
    print(f)
# welcome massage + function of user choice
def calculator():
    print("WELCOME TO MY CALCULATOR!!")
    choice = int(input("Select yours operator: \n1-ADD\n2-SUBTRACTION\n3-MULTIPLICATION\n4-DIVISION\n6-COS\n7-SIN\n8-TAN\n9-EXIT\nYour Choice: "))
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
        elif choice == 9:
            print("You choose Exit")
            print(f"Result = {exit()}")
        elif choice == 6:
            choice = int(input("Select yours operator: \n1-ADD\n2-SUBTRACTION\n3-MULTIPLICATION\n4-DIVISION\n6-COS\n7-SIN\n8-TAN\n9-EXIT\nYour Choice: "))


calculator()

"""# import cos + sin + tan math functions.
from math import cos, sin, tan"""


