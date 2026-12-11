def get_unique_elements(elements: list) -> list:
    natija = []

    for i in elements:
        if i not in natija:
            natija.append(i)

    return natija


print(get_unique_elements([1, 2, 2, 3, 3, 3]))
print(get_unique_elements(["a", "b", "a"]))