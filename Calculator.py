def sum(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multipy(x,y):
    return x*y
def divide(x,y):
    if y == 0:
        print("Division by zero is not possible!")
    return x/y
print("A Simple Calculator(only two number operations.)")
print('''1. Addition
2. Subtraction
3. Multiplication
4. Division''')
while exit != True:
    Choice = int(input("Enter your choice(1-4): "))
    if Choice>4:
        print("Enter a small number.\n")
    else:
        num1 = int(input("Enter your first number: "))
        num2 = int(input("Enter your second number: "))
        if Choice == 1:
            print(f"your answer is: {sum(num1,num2)}\n")
        elif Choice == 2:
            print(f"your answer is: {subtract(num1,num2)}\n")
        elif Choice == 3:
            print(f"your answer is: {multipy(num1,num2)}\n")
        elif Choice == 4:
            print(f"your answer is: {divide(num1,num2)}\n")
        else:
            print("Something went wrong! Please try again Later-")