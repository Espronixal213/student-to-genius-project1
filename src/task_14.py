statuses = []
if student["характеристики"]["упорство"] < 5:
    statuses.append("Выгорание")
    student["опыт"] //= 2
if student["характеристики"]["интеллект"] > 20:
    statuses.append("Одаренный")
if not statuses:
    statuses.append("Обычный")
student["статус"] = ", ".join(statuses)
print("📌 Текущий статус:", student["статус"])
