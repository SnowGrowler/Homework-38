def missing_number(arr):
    """Return the missing number from array containing distinct values from 1..n (one missing)."""
    n = len(arr) + 1
    return n * (n + 1) // 2 - sum(arr)

# Example
if __name__ == "__main__":
    print(missing_number([2, 3, 1, 5]))  # prints 4