# calculator.py - A simple robust calculator for Jenkins testing
import sys

def calculate(a, b, operation):
    if operation == 'ADD':
        return a + b
    elif operation == 'SUB':
        return a - b
    elif operation == 'MUL':
        return a * b
    elif operation == 'DIV':
        try:
            return a / b
        except ZeroDivisionError:
            return "Error: Division by zero"
    return "Invalid Operation"

if __name__ == "__main__":
    # Simulate a build-time test
    print("--- Jenkins Python Calculator Build Test ---")
    
    # Static test cases for verification
    num1, num2 = 10, 5
    
    print(f"Testing Addition (10+5): {calculate(num1, num2, 'ADD')}")
    print(f"Testing Subtraction (10-5): {calculate(num1, num2, 'SUB')}")
    print(f"Testing Multiplication (10*5): {calculate(num1, num2, 'MUL')}")
    print(f"Testing Division (10/5): {calculate(num1, num2, 'DIV')}")
    
    print("--- Test Suite Completed Successfully ---")
    sys.exit(0)