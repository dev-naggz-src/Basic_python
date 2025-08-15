# Basic Calculator Application

def display_banner():
    """
    Displays an ASCII art banner with the word "CALCULATOR" and
    a simple calculator image.
    """
    banner = """
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                                                                              ║
    ║    ██████╗ █████╗ ██╗      ██████╗ ████████╗ █████╗ ██╗     ██╗███████╗    ║
    ║   ██╔════╝██╔══██╗██║     ██╔═══██╗╚══██╔══╝██╔══██╗██║     ██║██╔════╝    ║
    ║   ██║     ███████║██║     ██║   ██║   ██║   ███████║██║     ██║███████╗    ║
    ║   ██║     ██╔══██║██║     ██║   ██║   ██║   ██╔══██║██║     ██║╚════██║    ║
    ║   ╚██████╗██║  ██║███████╗╚██████╔╝   ██║   ██║  ██║███████╗██║███████║    ║
    ║    ╚═════╝╚═╝  ╚═╝╚══════╝ ╚═════╝    ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝╚══════╝    ║
    ║                                                                              ║
    ║                          ┌─────────────────────┐                             ║
    ║                          │  _________________  │                             ║
    ║                          │ |                 | │                             ║
    ║                          │ |  0              | │                             ║
    ║                          │ |_________________| │                             ║
    ║                          │  ___ ___ ___   ___  │                             ║
    ║                          │ | 7 | 8 | 9 | | + | │                             ║
    ║                          │ |___|___|___| |___| │                             ║
    ║                          │ | 4 | 5 | 6 | | - | │                             ║
    ║                          │ |___|___|___| |___| │                             ║
    ║                          │ | 1 | 2 | 3 | | x | │                             ║
    ║                          │ |___|___|___| |___| │                             ║
    ║                          │ | . | 0 | = | | / | │                             ║
    ║                          │ |___|___|___| |___| │                             ║
    ║                          └─────────────────────┘                             ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def add(x, y):
    """
    Adds two numbers together.

    Args:
        x (float): First number
        y (float): Second number

    Returns:
        float: Sum of x and y
    """
    return x + y


def subtract(x, y):
    """
    Subtracts the second number from the first.

    Args:
        x (float): First number
        y (float): Second number

    Returns:
        float: Difference of x and y
    """
    return x - y


def multiply(x, y):
    """
    Multiplies two numbers together.

    Args:
        x (float): First number
        y (float): Second number

    Returns:
        float: Product of x and y
    """
    return x * y


def divide(x, y):
    """
    Divides the first number by the second.

    Args:
        x (float): First number (dividend)
        y (float): Second number (divisor)

    Returns:
        float: Quotient of x and y
        str: Error message if division by zero occurs
    """
    if y == 0:
        return "Error! Division by zero."
    return x / y


def get_number(prompt):
    """
    Gets a valid number from the user.

    Args:
        prompt (str): Message to display to the user

    Returns:
        float: Number entered by the user
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_operation():
    """
    Gets a valid operation choice from the user.

    Returns:
        str: Operation choice (+, -, *, /)
    """
    print("\nSelect operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")

    while True:
        choice = input("\nEnter choice (1/2/3/4 or +/-/*/): ")
        if choice in ['1', '+']:
            return '+'
        elif choice in ['2', '-']:
            return '-'
        elif choice in ['3', '*']:
            return '*'
        elif choice in ['4', '/']:
            return '/'
        else:
            print("Invalid input! Please enter a valid operation.")


def calculate():
    """
    Main calculation function that handles user input and performs operations.
    """
    num1 = get_number("Enter first number: ")
    operation = get_operation()
    num2 = get_number("Enter second number: ")

    if operation == '+':
        result = add(num1, num2)
    elif operation == '-':
        result = subtract(num1, num2)
    elif operation == '*':
        result = multiply(num1, num2)
    elif operation == '/':
        result = divide(num1, num2)

    print(f"\nResult: {num1} {operation} {num2} = {result}")


def main():
    """
    Main function that runs the calculator application.
    """
    display_banner()
    print("Welcome to the Python Calculator!")

    while True:
        calculate()
        again = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        if again not in ['yes', 'y']:
            print("\nThank you for using the calculator. Goodbye!")
            break


# Run the calculator application
if __name__ == "__main__":
    main()