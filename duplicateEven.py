def(arr: List[int]) -> List[int]:

    result = []

    for i in range(len(arr)):

        result.append(arr[i])

        if arr[i] % 2 == 0:
            result.append(arr[i])

    return result[:len(arr)]
