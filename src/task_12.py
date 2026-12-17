import random

secret = random.randint(1, 10)
won = False
for guess in [5, 7, 3]:
    if guess == secret:
        gain = int(50 * student.get("коэф_опыта", 1.0))
        student["опыт"] += gain
        print(f"🎉 Победа! +{gain} XP")
        won = True
        break
if not won:
    student["характеристики"]["упорство"] = max(0, student["характеристики"]["упорство"] - 1)
    print(f"😞 Не угадал (было {secret}). Упорство -1.")
