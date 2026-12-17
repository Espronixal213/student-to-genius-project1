total_points = 10
add_int, add_cre, add_per = 4, 3, 3

if add_int >= 0 and add_cre >= 0 and add_per >= 0 and (add_int + add_cre + add_per) <= total_points:
    student["характеристики"]["интеллект"] += add_int
    student["характеристики"]["креативность"] += add_cre
    student["характеристики"]["упорство"] += add_per
    print("✅ Стартовые очки распределены:", student["характеристики"])
else:
    print("❌ Ошибка: превышен лимит в 10 очков!")
