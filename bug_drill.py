def get_average(numbers):
    if len(numbers) == 0:
        return 0
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

scores = [80, 90, 100]
empty_scores = []

print("Average 1:", get_average(scores))
print("Average 2:", get_average(empty_scores))