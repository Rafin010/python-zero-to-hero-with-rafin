def calculate_average(*scores):
    """Return the average of any number of scores."""
    return sum(scores) / len(scores)

print(calculate_average(80, 90, 100))
