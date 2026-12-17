def average(values):
    """Return the mean of a non-empty list of numbers."""
    total = 0
    for i in range(len(values)):
        total += values[i]
    return total / len(values)


def maximum(values):
    """Return the largest number in a non-empty list."""
    best = values[0]
    for value in values[1:]:
        if value > best:
            best = value
    return best
