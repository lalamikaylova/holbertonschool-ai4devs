def average_scores(students):
    totals = {}
    for student in students:
        name = student["name"]
        scores = student["scores"]
        totals[name] = sum(scores) / len(scores)
    return totals


def main():
    records = [
        {"name": "Ali", "scores": [80, 90, 85]},
        {"name": "Leyla", "scores": []},
    ]
    print(average_scores(records))


if __name__ == "__main__":
    main()
