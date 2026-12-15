def binary_search(numbers: list[int], target: int) -> int:
    """Return the index of target in a sorted list, or -1 if not found."""
    low = 0
    high = len(numbers) - 1

    while low <= high:
        middle = low + (high - low) // 2

        if numbers[middle] == target:
            return middle
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


if __name__ == "__main__":
    values = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print(binary_search(values, 23))
