def calculator():
    print("--- Alex's Python CLI Calculator ---")
    print("Type 'quit' to exit.")

    while True:
        try:
            user_input = input("\nEnter expression (e.g., 10 + 5) or 'quit': ").lower()
            
            if user_input == 'quit':
                print("Closing calculator. Happy coding!")
                break

            # This handles the math safely
            # Using eval() is okay for a local CLI, but we use a simple split for logic
            parts = user_input.split()
            if len(parts) != 3:
                print("Error: Please use the format 'Number Operator Number' (e.g., 5 * 5)")
                continue

            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Error: You can't divide by zero!")
                    continue
                result = num1 / num2
            else:
                print("Error: Unknown operator. Use +, -, *, or /")
                continue

            print(f"Result: {result}")

        except ValueError:
            print("Error: Please enter valid numbers.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculator()
