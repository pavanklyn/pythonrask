# Exception Handling Demonstration in Python

# 1. Syntax Error Example
# NOTE: Syntax errors happen before running, so we can’t "catch" them directly.
# Example (uncomment to see syntax error):
# eval("x === y")   # invalid syntax

print("------ Exception Handling Examples ------")

# 2. ZeroDivisionError
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("Error:", e)

# 3. ValueError
try:
    num = int("abc")  # invalid integer
except ValueError as e:
    print("Error:", e)

# 4. TypeError
try:
    add = "10" + 5   # mixing str and int
except TypeError as e:
    print("Error:", e)

# 5. finally block
try:
    x = 10 / 2
finally:
    print("Finally block always runs!")

# 6. Multiple exceptions in one try block
try:
    x = int("abc")    # ValueError
    y = 10 / 0        # ZeroDivisionError
except ValueError:
    print("Caught a ValueError!")
except ZeroDivisionError:
    print("Caught a ZeroDivisionError!")

# 7. File handling error
try:
    f = open("non_existing_file.txt", "r")
except FileNotFoundError as e:
    print("File Error:", e)

# 8. Catch all exceptions
try:
    unknown = 10 / "x"
except Exception as e:
    print("Caught any exception:", e)

# 9. Custom error message (User-defined Exception)
class NegativeNumberError(Exception):
    pass

try:
    n = -5
    if n < 0:
        raise NegativeNumberError("Custom Error: Negative numbers are not allowed!")
except NegativeNumberError as e:
    print(e)

# 10. Safe Calculator
def safe_calculator(a, b, op):
    try:
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            return a / b
        else:
            raise ValueError("Invalid operator!")
    except ZeroDivisionError:
        return "Error: Division by zero!"
    except Exception as e:
        return f"Unexpected Error: {e}"

print("\n------ Safe Calculator ------")
print("10 + 5 =", safe_calculator(10, 5, "+"))
print("10 / 0 =", safe_calculator(10, 0, "/"))
print("10 & 5 =", safe_calculator(10, 5, "&"))
