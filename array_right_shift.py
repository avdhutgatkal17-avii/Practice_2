def rightShift(arr: list[int], k: int) -> list[int]:

    n = len(arr)

    result = [0] * n

    if k >= n:
        return result

    for i in range(n - k):
        result[i + k] = arr[i]

    return result
