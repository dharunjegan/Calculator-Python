# calculator.py

def calculate_numbers(num1, num2, operator):
    """
    Performs the selected arithmetic operation on two numbers.
    Returns the result or an error message.
    """
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        # Handle division by zero
        if num2 == 0:
            return "Error: Cannot divide by zero."
        else:
            return num1 / num2
    else:
        return "Error: Invalid operator selected."

def main():
    """
    Main function to run the calculator program.
    """
    print("======================================")
    print("      Welcome to Simple Calculator    ")
    print("======================================")
    
    while True:
        # --- Step 1: Get user input ---
        try:
            # Prompt for the first number and convert it to a float
            num1_str = input("Enter the first number: ")
            num1 = float(num1_str)

            # Prompt for the second number and convert it to a float
            num2_str = input("Enter the second number: ")
            num2 = float(num2_str)

        except ValueError:
            
            print("\nInvalid input! Please enter numbers only.\n")
            continue  

        
        print("\nSelect an operation:")
        print("+ : Addition")
        print("- : Subtraction")
        print("* : Multiplication")
        print("/ : Division")
        operator = input("Enter your choice (+, -, *, /): ")

        
        result = calculate_numbers(num1, num2, operator)
        print("\n--------------------------")
        
        if isinstance(result, str) and result.startswith("Error"):
            print(result)
        else:
            
            print(f"Result: {num1} {operator} {num2} = {result}")
        print("--------------------------\n")

        
        another_calculation = input("Do you want to perform another calculation? (yes/no): ").lower()
        if another_calculation != 'yes':
            break  

    print("\nThank you for using the calculator. Goodbye!")


if __name__ == "__main__":
    main()