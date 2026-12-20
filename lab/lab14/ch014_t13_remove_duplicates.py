def remove_duplicates(numbers):
    result = []
    for n in numbers:
        if n not in result:
            result.append(n)
    return result
