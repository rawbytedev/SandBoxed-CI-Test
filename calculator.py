def add(a: int, b: int) -> int:
    """Return the sum of two numbers."""
    return a + b


def multiply(a: int, b: int) -> int:
    """Return the product of two numbers."""
    return a * b


def first_n(items, n: int):
    """Return the first n items of a sequence."""
    # BUG: off-by-one, returns one item too many
    return list(items)[: n + 1]
