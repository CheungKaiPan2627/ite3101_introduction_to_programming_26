def digit_sum(n):
    total = 0
    for digit in str(abs(n)):
        total += int(digit)
    return total
