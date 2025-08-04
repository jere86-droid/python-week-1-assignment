while True:
    # Get numbers from user
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    
    # Get the operation
    operation = input("Enter an operation (+, -, *, /, **): ")
    
    # Perform the operation
    if operation == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif operation == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif operation == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("You can't divide by zero!")
    elif operation == "**":
        result = num1 ** num2
        print(f"{num1} ** {num2} = {result}")
    else:
        print("Sorry, that's not a valid operation.")
    
    # Ask if user wants to continue
    again = input("Do you want to calculate again? (yes/no): ")
    
    if again.lower() != "yes":
        print("Goodbye! 👋")
        break
