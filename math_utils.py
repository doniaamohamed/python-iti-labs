# **Task 1:**
# - Create a Python module called `math_utils.py` that contains two functions:
#   - `add(a, b)`: Returns the sum of two numbers.
#   - `subtract(a, b)`: Returns the difference between two numbers.
#   - `multiply(a, b)`: Returns  multiply between two numbers.
#   -  `division(a, b)`: Returns  division between two numbers.
#         - handel **ZeroDivisionError**
# - In another Python script, **import** the module and test both functions.
# - Modify the program above to import `math_utils` as `mu`.
# - Call the functions using `mu.add()` and `mu.subtract()` and `mu.multiply()` and `mu.division()`.
# - Modify the import statement to import only `add` from `math_utils`.
# - Call the function **without** using the module name.

def add(a,b):
     return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    
    return a*b

def division(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error:cannot divide by zero!"

