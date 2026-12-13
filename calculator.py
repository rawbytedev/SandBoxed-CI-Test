def add(a: int, b: int) -> int:
    """Return the sum of two numbers."""
    return a + b


def multiply(a: int, b: int) -> int:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b."""
    # BUG: dividing by zero raises ZeroDivisionError instead of ValueError
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
