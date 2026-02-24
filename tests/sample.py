# Sample Python Script

def greet(name):
    """Greet someone by name."""
    return f"Hello, {name}!"


def add_numbers(a, b):
    """Add two numbers together."""
    return a + b


def main():
    """Main function to demonstrate the script."""
    # Greet the user
    user_name = "World"
    print(greet(user_name))
    
    # Perform a simple calculation
    num1 = 10
    num2 = 5
    result = add_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is: {result}")


if __name__ == "__main__":
    main()