days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
schedule = [[1,1,0,1,0,0],[0,1,1,1,0,0],[1,0,1,0,0,0],[1,1,1,1,0,0],[0,1,0,1,0,0],[0,0,1,0,0,0],[0,0,0,0,0,0]]
for d, row in zip(days, schedule):
    free = [f"{i+1}-я" for i, val in enumerate(row) if val == 0]
    print(f"{d}: свободные пары -> {', '.join(free)}")
