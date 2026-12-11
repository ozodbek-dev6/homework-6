def find_min_max(numbers):
    kichik = min(numbers)
    katta = max(numbers)

    return (kichik, katta)


print(find_min_max([3, 5, 1, 8]))
print(find_min_max([-10, 0, 10]))