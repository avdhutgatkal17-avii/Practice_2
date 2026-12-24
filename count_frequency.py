def countFreq(n: int) -> list[int]:

    num = str(n)

    freq = [0] * 10

    for digit in num:
        digit = int(digit)
        freq[digit] = freq[digit] + 1

    return freq
