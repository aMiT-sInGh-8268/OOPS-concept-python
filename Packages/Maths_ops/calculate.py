from .basic import add, sub
from .advance import mul, div

def calculate(a, b, operation):
    operations = {
        "add": add,
        "subtract": sub,
        "multiply": mul,
        "divide": div,
    }
    if operation not in operations:
        raise ValueError(f"Unsupported operation: {operation}")
    return operations[operation](a, b)