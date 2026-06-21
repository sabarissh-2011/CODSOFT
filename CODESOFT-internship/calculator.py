def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero is not allowed."
    return x / y

def calculator():
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
            continue

        print("Select Operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        
        choice = input("Enter choice (1/2/3/4/5): ")

        if choice == '1':
            print("Result:", num1, "+", num2, "=", add(num1, num2))
        elif choice == '2':
            print("Result:", num1, "-", num2, "=", subtract(num1, num2))
        elif choice == '3':
            print("Result:", num1, "*", num2, "=", multiply(num1, num2))
        elif choice == '4':
            print("Result:", num1, "/", num2, "=", divide(num1, num2))
        elif choice == '5':
            print("Exiting calculator. Good luck with your internship!")
            break
        else:
            print("Invalid choice! Please select a valid operation.")
            
        again = input("Do you want to perform another calculation? (yes/no): ").lower().strip()
        if again != 'yes' and again != 'y':
            print("Goodbye!")
            break

calculator()