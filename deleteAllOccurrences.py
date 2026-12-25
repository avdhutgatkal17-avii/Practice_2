def d(arr: List[int], X: int) -> List[int]:

    n = len(arr)
    j = 0

    for i in range(n):

        if arr[i] != X:
            arr[j] = arr[i]
            j += 1

    for i in range(j, n):
        arr[i] = 0

    return arr
