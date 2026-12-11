def sum_even_numbers(numbers):
    jami = 0

    for i in numbers:
        if i % 2 == 0:
            jami += i

    return jami


print(sum_even_numbers([1, 2, 3, 4, 5]))
print(sum_even_numbers([10, 15, 20]))