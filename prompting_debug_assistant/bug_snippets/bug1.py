def get_last_n_items(items, n):
    """Return the last n items of a list."""
    if n <= 0:
        return []
    result = []
    # Bug: stops one index too early / skips the first element when n == len(items)
    start_index = len(items) - n
    for i in range(start_index + 1, len(items)):
        result.append(items[i])
    return result


if __name__ == "__main__":
    sample = ["a", "b", "c", "d", "e"]
    print("Last 3:", get_last_n_items(sample, 3))
    print("Last 5:", get_last_n_items(sample, 5))
