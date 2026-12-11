def add_task(tasks, task, time):
    if len(time) == 5 and time[2] == ":":
        soat = int(time[0:2])
        minut = int(time[3:5])

        if soat >= 0 and soat <= 23 and minut >= 0 and minut <= 59:
            tasks[task] = time


def remove_task(tasks, task):
    if task in tasks:
        del tasks[task]
        return True

    return False


def show_schedule(tasks):
    natija = []

    for task in tasks:
        natija.append((task, tasks[task]))

    natija.sort(key=lambda x: x[1])

    return natija


tasks = {}

n = int(input("Vazifalar soni: "))

for i in range(n):
    task = input("Vazifa nomi: ")
    time = input("Vaqt: ")

    add_task(tasks, task, time)


print("Jadval:", show_schedule(tasks))

task = input("O'chiriladigan vazifa: ")
print("Natija:", remove_task(tasks, task))

print("Yakuniy jadval:", show_schedule(tasks))