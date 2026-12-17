student["навыки"] = {"Python": 0, "Алгоритмы": 0, "Анализ данных": 0, "ML": 0}

def train_skill(profile, skill, hours, mult=1.0):
    for _ in range(hours):
        if profile["навыки"][skill] >= 100:
            break
        profile["навыки"][skill] = min(100, profile["навыки"][skill] + int(5 * mult))

train_skill(student, "Python", 12)
train_skill(student, "Алгоритмы", 8)
print("📚 Навыки:", student["навыки"])
