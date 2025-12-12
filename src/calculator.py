"""Simple calculator functions with a bug to fix."""


def sum_range(start: int, end: int) -> int:
    """Sum all integers from start to end (inclusive).
    
    Args:
        start: The starting number
        end: The ending number (should be included in sum)
    
    Returns:
        Sum of all integers from start to end
    
    Example:
        >>> sum_range(1, 5)
        15  # 1 + 2 + 3 + 4 + 5
    """
    total = 0
    for i in range(start, end):  # BUG: should be range(start, end + 1)
        total += i
    return total

