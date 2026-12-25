def leftShift(arr: list[int], k: int) -> list[int]:

    n = len(arr)

    result = [0] * n

    if k >= n:
        return result

    for i in range(k, n):
        result[i - k] = arr[i]

    return result
