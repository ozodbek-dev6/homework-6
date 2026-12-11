def count_positive_numbers(numbers: list[int]) -> int:
    count = 0

    for i in numbers:
        if i > 0:
            count += 1

    return count


print(count_positive_numbers([-1, 2, 3, -4, 5]))
print(count_positive_numbers([-10, -5, 0, 1]))