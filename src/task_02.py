def calculate_xp(level):
    return round(100 * (level ** 1.5))

for lvl in range(1, 11):
    print(f"Уровень {lvl:2d} -> требуется {calculate_xp(lvl)} XP")
