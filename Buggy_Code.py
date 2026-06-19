def sum_numbers(numbers):
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
    return total

print(sum_numbers([1, 2, 3]))
