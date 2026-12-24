def countFreq(n: int, k: int) -> list[int]:

    num = str(n)

    freq = [0] * 10

    for digit in num:
        digit = int(digit)
        freq[digit] = freq[digit] + 1

    result = []

    for i in range(10):
        if freq[i] >= k:
            result.append(i)

    return result
