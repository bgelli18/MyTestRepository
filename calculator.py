#!/usr/bin/env python3
"""
Simple Calculator
Performs basic arithmetic operations: addition, subtraction, multiplication, division, square
"""

def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract two numbers"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def square(x):
    return x * x

def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x / y

def get_number(prompt):
    """Get a valid number from user input"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    """Main calculator interface"""
    print("=== Simple Calculator ===")
    print("Available operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Square (x²)")
    print("6. Exit")

    while True:
        print("\n" + "="*30)
        choice = input("Enter your choice (1-6): ")

        if choice == '6':
            print("Goodbye!")
            break

        if choice not in ['1', '2', '3', '4', '5']:
            print("Invalid choice. Please enter a number between 1 and 6.")
            continue

        # Perform calculation
        try:
            if choice == '5':
                num1 = get_number("Enter number: ")
                result = square(num1)
                print(f"\nResult: {num1}² = {result}")
            else:
                num1 = get_number("Enter first number: ")
                num2 = get_number("Enter second number: ")
                if choice == '1':
                    result = add(num1, num2)
                    operator = "+"
                elif choice == '2':
                    result = subtract(num1, num2)
                    operator = "-"
                elif choice == '3':
                    result = multiply(num1, num2)
                    operator = "*"
                elif choice == '4':
                    result = divide(num1, num2)
                    operator = "/"
                print(f"\nResult: {num1} {operator} {num2} = {result}")
        except ValueError as e:
            print(f"\nError: {e}")

if __name__ == "__main__":
    main()
