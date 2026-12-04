def average(numbers):
    """Return the average of a list of numbers."""
    total = sum(numbers)
    return total / len(numbers)   # BUG 1: crashes on empty list
