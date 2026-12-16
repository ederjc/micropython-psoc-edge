def average(values):
    """Return the mean of a non-empty list of numbers."""
    total = 0
    for i in range(len(values)):
        total += values[i]
    return total / len(values)
