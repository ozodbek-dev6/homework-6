def add_order(menu, order, item, qty):
    if item in menu and qty > 0:
        order[item] = qty


def calculate_total(menu, order):
    total = 0

    for item in order:
        total += menu[item] * order[item]

    return total


def apply_discount(total, percent):
    return total - (total * percent / 100)


menu = {
    "Burger": 10,
    "Fries": 4,
    "Pizza": 15
}

order = {}

n = int(input("Nechta mahsulot olasiz: "))

for i in range(n):
    item = input("Mahsulot nomi: ")
    qty = int(input("Miqdori: "))
    add_order(menu, order, item, qty)

total = calculate_total(menu, order)

print("Buyurtma:", order)
print("Umumiy hisob:", total)

percent = float(input("Chegirma foizi: "))
print("Chegirmadan keyin:", apply_discount(total, percent))