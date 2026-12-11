def add_steps(steps_log, day, steps):
    if steps >= 0:
        steps_log[day] = steps


def calculate_average(steps_log):
    jami = 0

    for kun in steps_log:
        jami += steps_log[kun]

    if len(steps_log) == 0:
        return 0

    return jami / len(steps_log)


def check_goal(steps_log, daily_goal):
    for kun in steps_log:
        if steps_log[kun] >= daily_goal:
            print(kun, "bajarildi")
        else:
            print(kun, "bajarilmadi")


steps_log = {}

n = int(input("Necha kun: "))

for i in range(n):
    day = input("Sanani kiritin: ")
    steps = int(input("Qadamlar soni: "))

    add_steps(steps_log, day, steps)

print("Qadamlar:", steps_log)

print("O'rtacha:", calculate_average(steps_log))

daily_goal = int(input("Kunlik maqsad: "))

check_goal(steps_log, daily_goal)