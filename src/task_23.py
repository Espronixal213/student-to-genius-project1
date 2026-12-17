for _ in range(30):
    incomplete = {k: v for k, v in student["навыки"].items() if v < 100}
    if not incomplete:
        break
    weakest = min(incomplete, key=incomplete.get)
    student["навыки"][weakest] = min(100, student["навыки"][weakest] + 5)

student["уровень"] += sum(student["навыки"].values()) // 100
print("⚙️ Оптимизированные навыки:", student["навыки"])
