def duplicateZeros(arr: List[int]) -> List[int]:

    result = []

    for i in range(len(arr)):

        result.append(arr[i])

        if arr[i] == 0:
            result.append(0)

    return result[:len(arr)]
