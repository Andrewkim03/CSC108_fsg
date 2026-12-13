def get_grade_info(scores: tuple[int, ...]) -> tuple[int, int, float]:
    """Return a tuple of (min_score, max_score, average_score)."""
    lowest = min(scores)
    highest = max(scores)
    average = round(sum(scores) / len(scores), 1)
    
    return (lowest, highest, average)


# Test cases
print(get_grade_info((80, 95, 70, 90, 85)))  # Output: (70, 95, 84.0)
print(get_grade_info((100, 90)))