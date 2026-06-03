def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def main():
    print("Welcome to the Python Calculator! Type 'exit' to quit.")
    while True:
        user_input = input("calc>").strip()
        if user_input.lower() == 'exit':
            break

        try:
            # simple parsing: expect something like "5 + 3")
            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid input. Please enter a format like: 5 + 3")
                continue

            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])

            if operator == '+':
                print(add(num1, num2))
            elif operator == '-':
                print(subtract(num1, num2))
            elif operator == '*':
                print(multiply(num1, num2))
            elif operator == '/':
                print(divide(num1, num2))
            else:
                print("Unknown operator. Please use +, -, *, or /.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()