import random

days_history, xp_history, level_history = [], [], []
for day in range(1, 101):
    student["опыт"] += int(random.randint(15, 35) * student.get("коэф_опыта", 1.0))
    while student["опыт"] >= calculate_xp(student["уровень"]):
        student["опыт"] -= calculate_xp(student["уровень"])
        student["уровень"] += 1
    stat = random.choice(["интеллект", "креативность", "упорство"])
    student["характеристики"][stat] += random.choice([0, 1])
    days_history.append(day)
    xp_history.append(student["опыт"])
    level_history.append(student["уровень"])

print(f"✅ Итог 100 дней: Уровень {student['уровень']}, XP {student['опыт']}")
