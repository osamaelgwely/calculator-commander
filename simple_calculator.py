import math

MENU = {
    1: "Addition",
    2: "Subtraction",
    3: "Multiplication",
    4: "Division",
    5: "Power",
    6: "Square Root",
    0: "Exit"
}

print("Welcome to Calculator Commander")
print("===============================")

while True:
    print("\n-----------------------")
    for key, value in MENU.items():
        print(f"{key}: {value}")

    try:
        operation = int(input("\nSelect an operation: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    if operation == 0:
        print("Exiting the program. Goodbye!")
        break

    if operation not in MENU:
        print("Invalid operation selected. Please try again.")
        continue

    try:
        X = float(input("Enter the X value: "))
        Y = float(input("Enter the Y value: "))
    except ValueError:
        print("Invalid input! Please enter valid numbers.")
        continue

    if operation == 1:
        result = X + Y
        print(f"The Result is: {result}")
    elif operation == 2:
        result = X - Y
        print(f"The Result is: {result}")
    elif operation == 3:
        result = X * Y
        print(f"The Result is: {result}")
    elif operation == 4:
        if Y == 0:
            print("Error: Cannot divide by zero!")
        else:
            result = X / Y
            print(f"The Result is: {result}")
    elif operation == 5:
        result = math.pow(X, Y)
        print(f"The Result is: {result}")
    elif operation == 6:
        if X < 0 or Y < 0:
            print("Error: Cannot calculate square root of a negative number!")
        else:
            print(f"The Result is: √{X} = {math.sqrt(X)} | √{Y} = {math.sqrt(Y)}")