def rotateArray(arr: List[int], r: int) -> List[int]:

    n = len(arr)

    if n == 0:
        return arr

    r = r % n

    arr[:] = arr[r:] + arr[:r]

    return arr
