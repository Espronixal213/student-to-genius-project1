import matplotlib.pyplot as plt
import numpy as np

fig = plt.figure(figsize=(12, 7.5))
fig.suptitle(f"ФИНАЛЬНЫЙ ДАШБОРД СТУДЕНТА: {student.get('имя', 'Алексей').upper()}", fontsize=14, fontweight="bold", color="#111111")

# 1. Характеристики (столбчатая диаграмма)
ax1 = fig.add_subplot(2, 2, 1)
stats = student.get("характеристики", {"интеллект": 20, "креативность": 18, "упорство": 19})
ax1.bar([k.capitalize() for k in stats.keys()], list(stats.values()), color=["#222222", "#666666", "#999999"], edgecolor="black")
ax1.set_title("Итоговые характеристики", fontweight="bold")
ax1.grid(axis="y", ls="--", alpha=0.5, color="#888888")

# 2. Навыки (горизонтальная диаграмма)
ax2 = fig.add_subplot(2, 2, 2)
skills = student.get("навыки", {"Python": 90, "Алгоритмы": 80, "Анализ данных": 85, "ML": 75})
ax2.barh(list(skills.keys()), list(skills.values()), color="#555555", edgecolor="black")
ax2.set_xlim(0, 105)
ax2.set_title("Уровень владения навыками (%)", fontweight="bold")
ax2.grid(axis="x", ls="--", alpha=0.5, color="#888888")

# 3. Сравнение с Великими умами
ax3 = fig.add_subplot(2, 2, 3)
names = ["Студент", "Торвальдс", "Тьюринг", "Тесла", "Эйнштейн"]
vals = [student.get("индекс_гениальности", 800), 860, 930, 950, 980]
colors = ["#111111", "#888888", "#888888", "#888888", "#888888"]
ax3.bar(names, vals, color=colors, edgecolor="black")
ax3.set_ylim(0, 1100)
ax3.set_title("Индекс Гениальности vs Великие умы", fontweight="bold")
ax3.tick_params(axis="x", rotation=15)
ax3.grid(axis="y", ls="--", alpha=0.5, color="#888888")

# 4. Сводка достижений и статуса
ax4 = fig.add_subplot(2, 2, 4)
ax4.axis("off")
summary_text = (
    f"• Итоговый уровень: {student.get('уровень', 15)}\n"
    f"• Специализация: {student.get('специализация', 'Программист')}\n"
    f"• Индекс Гениальности: {student.get('индекс_гениальности', 800)} / 1000\n"
    f"• Оценка защиты проекта: {student.get('балл_защиты', 85)} / 100\n"
    f"• Получено достижений: {len(student.get('достижения', []))}\n"
    f"• Статус: {student.get('статус', 'Одаренный')}"
)
ax4.text(0.05, 0.5, summary_text, va="center", ha="left", fontsize=11,
         bbox=dict(boxstyle="round,pad=0.8", facecolor="#f0f0f0", edgecolor="black", lw=1.5))
ax4.set_title("Финальная карточка профиля", fontweight="bold")

plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig("assets/final_dashboard.png", dpi=150)
plt.show()
