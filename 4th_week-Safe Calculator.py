from typing import TypeVar, Generic, List, Dict, Any, Optional

T = TypeVar('T')

class InvalidOperationError(Exception):
    pass


def safe_calculator():
    while True:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            operator = input("Enter operation (+, -, *, /): ").strip()

            if operator == "+":
                result = a + b
            elif operator == "-":
                result = a - b
            elif operator == "*":
                result = a * b
            elif operator == "/":
                result = a / b
            else:
                raise InvalidOperationError(f"Unsupported operator: {operator}")

            print(f"result: {result}")
            break

        except ValueError:
            print("Error: Please enter valid numeric values.")
        except ZeroDivisionError:
            print("Error: Can not devide by zero")
        except InvalidOperationError as e:
            print(f"Error: {e}")
        finally:
            print("Calculation attempt finished.")

if __name__ == "__main__":
    safe_calculator()