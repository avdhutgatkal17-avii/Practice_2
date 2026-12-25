def insertAtPosition(arr: list[int], X: int, P: int) -> list[int]:

    n = len(arr)

    for i in range(n - 1, P, -1):
        arr[i] = arr[i - 1]

    arr[P] = X

    return arr
