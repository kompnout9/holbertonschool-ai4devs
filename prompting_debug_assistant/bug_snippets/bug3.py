def get_average_score(students):
    total = 0
    count = 0

    for student in students:
        score = student["score"]
        total += score
        count += 1

    return total / count


group = []
print("Average:", get_average_score(group))