def get_last_n_items(items, n):
    if n <= 0:
        return []
    if n >= len(items):
        return list(items)
    return items[-n:]


def main():
    data = [1, 2, 3, 4, 5]
    assert get_last_n_items(data, 3) == [3, 4, 5]
    assert get_last_n_items(data, 5) == [1, 2, 3, 4, 5]
    assert get_last_n_items(data, 0) == []
    print(get_last_n_items(data, 3))


if __name__ == "__main__":
    main()
