def capitalize_names(names: list[str]) -> list[str]:
    natija = []

    for i in names:
        natija.append(i.capitalize())

    return natija


print(capitalize_names(["ali", "olIM", "javLon"]))
print(capitalize_names(["MUROD", "jasur"]))