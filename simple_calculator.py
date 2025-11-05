def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

print("Welcome to Kalu's Calculator!")

while True:
    print("\nChoose operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("Q. Quit")

    choice = input("Enter choice (1/2/3/4/Q): ").strip().lower()

    if choice == 'q':
        print("Goodbye and thanks for playing")
        break

    if choice not in ['1', '2', '3', '4']:
        print("Invalid choice. Please enter 1, 2, 3, 4, or Q.")
        continue

    # Get first number
    while True:
        num1_input = input("Enter first number (or Q to quit): ").strip().lower()
        if num1_input == 'q':
            print("Goodbye and thanks for playing")
            exit()
        try:
            num1 = float(num1_input)
            break
        except ValueError:
            print("That's not a number. Try again.")

    # Get second number
    while True:
        num2_input = input("Enter second number (or Q to quit): ").strip().lower()
        if num2_input == 'q':
            print("Goodbye and thanks for playing")
            exit()
        try:
            num2 = float(num2_input)
            break
        except ValueError:
            print("That's not a number. Try again.")

    # Perform operation
    if choice == '1':
        print("Result:", add(num1, num2))
    elif choice == '2':
        print("Result:", subtract(num1, num2))
    elif choice == '3':
        print("Result:", multiply(num1, num2))
    elif choice == '4':
        print("Result:", divide(num1, num2))