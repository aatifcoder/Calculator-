# calculator.py
def add(a, b):
    """Returns the sum of a and b."""
    return a+b

def subtract(a, b):
    """Returns the subtraction of a and b."""
    return a-b

def multiply(a, b):
    """Returns the product of a and b."""
    return a*b

def divide(a, b):
    """Returns the division of a and b; handle the division by zero."""
    if b == 0:
        return "Error: division by zero"
    return a/b

def display_history(history):
    """Display the history of calculations."""
    if not history:
        print("No calculations have been performed yet.")
    else:
        print("\nCalculations history:")
        for record in history:
            op, num1, num2, result = record
            print(f"{num1} {op} {num2} = {result}")


def main():
    # List to save history of calculations
    history = []

    # Menu of options to operations and symbol functions
    operations = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide)
    }

    while True:
        print("\n----- Calculator Menu -----")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. View Calculation History")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "6":
            print("Exiting the calculator. Thank you!")
            break
        elif choice == "5":
            display_history(history)
            continue
        elif choice in operations:
            op_symbol, func = operations[choice]
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            result = func(num1, num2)
            print("Result: ", result)
            history.append((op_symbol, num1, num2, result))
        else:
            print("Invalid choice. Please select one of the options.")

if __name__ == "__main__":
    main()
