# Simple Command Line Calculator
while True:
    print("\n--- Simple Calculator ---")
    print("Enter 'exit' to quit")
    # Get user input
    operation = input("Choose operation (+, -, *, /): ")
    # Exit condition
    if operation.lower() == "exit":
        print("Exiting calculator. Goodbye!")
        break
    # Get numbers from user
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid number. Please enter numeric values.")
        continue
    # Perform calculation
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error: Division by zero is not allowed.")
            continue
    else:
        print("Invalid operation. Please choose +, -, *, or /.")
        continue
    # Output result
    print(f"Result: {result}")
