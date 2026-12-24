def anagram(n1: int, n2: int) -> bool:

    num1 = str(n1)
    num2 = str(n2)

    if len(num1) != len(num2):
        return False

    for digit in num1:
        if num1.count(digit) != num2.count(digit):
            return False

    return True
