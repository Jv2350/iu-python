def calculate_average(scores):
    valid_scores = []

    for score in scores:
        if score >= 0 and score <= 100:
            valid_scores.append(score)

    total = sum(valid_scores)
    average = total / len(valid_scores) if valid_scores else 0

    return average, valid_scores


scores = [75, 82, -5, 91, 110, 68]

average, valid_scores = calculate_average(scores)

print("Valid scores:", valid_scores)
print("Average:", average)
print("Number of scores:", len(valid_scores))
