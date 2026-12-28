def average_scores(students):
    totals = {}
    for student in students:
        name = student["name"]
        scores = student.get("scores", [])
        totals[name] = sum(scores) / len(scores) if scores else 0.0
    return totals


def main():
    records = [
        {"name": "Ali", "scores": [80, 90, 85]},
        {"name": "Leyla", "scores": []},
    ]
    result = average_scores(records)
    assert result["Ali"] == 85.0
    assert result["Leyla"] == 0.0
    print(result)


if __name__ == "__main__":
    main()
