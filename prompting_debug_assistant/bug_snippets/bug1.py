def get_last_n_items(items, n):
    if n <= 0:
        return []
    start = len(items) - n - 1
    result = []
    for i in range(start, len(items)):
        result.append(items[i])
    return result


def main():
    data = ["a", "b", "c", "d", "e"]
    print("Last 2:", get_last_n_items(data, 2))
    print("All:", get_last_n_items(data, 5))


if __name__ == "__main__":
    main()
