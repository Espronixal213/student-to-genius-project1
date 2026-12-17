import random

hour, speed, met = 1, 1.0, False
while hour <= 12 and student["навыки"]["Анализ данных"] < 100:
    if not met and random.random() < 0.25:
        met, speed = True, 2.0
        print(f"🤝 Встречен ментор на {hour}-м часу!")
    student["навыки"]["Анализ данных"] = min(100, student["навыки"]["Анализ данных"] + int(5 * speed))
    hour += 1
print("📈 Анализ данных:", student["навыки"]["Анализ данных"])
