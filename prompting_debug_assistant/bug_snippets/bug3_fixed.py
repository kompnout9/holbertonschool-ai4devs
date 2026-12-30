def calculate_average_scores(students):
    """Return a dictionary mapping each student's name to their average score."""
    averages = {}
    for student in students:
        name = student["name"]
        scores = student["scores"]
        if not scores:
            averages[name] = 0
        else:
            avg = sum(scores) / len(scores)
            averages[name] = round(avg, 2)
    return averages


if __name__ == "__main__":
    data = [
        {"name": "Alice", "scores": [90, 85, 92]},
        {"name": "Bob", "scores": []},
        {"name": "Charlie", "scores": [78, 81, 79]}
    ]
    print(calculate_average_scores(data))
