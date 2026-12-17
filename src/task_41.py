import matplotlib.pyplot as plt
import matplotlib.patches as patches
from datetime import datetime
import os

os.makedirs("assets", exist_ok=True)

fig, ax = plt.subplots(figsize=(10, 6.5))
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.5)
ax.axis("off")

# Двойная рамка сертификата в оттенках серого
ax.add_patch(patches.Rectangle((0.2, 0.2), 9.6, 6.1, facecolor="#fafafa", edgecolor="#111111", lw=4))
ax.add_patch(patches.Rectangle((0.38, 0.38), 9.24, 5.74, facecolor="none", edgecolor="#666666", lw=1.5, ls="--"))

ax.text(5, 5.4, "СЕРТИФИКАТ ГЕНИЯ", ha="center", va="center", fontsize=24, fontweight="bold", color="#111111")
ax.text(5, 4.85, "Настоящим документом подтверждается, что", ha="center", va="center", fontsize=12, color="#444444")

student_name = student.get("имя", "Алексей").upper()
ax.text(5, 4.15, student_name, ha="center", va="center", fontsize=22, fontweight="bold", color="#000000",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#e6e6e6", edgecolor="#222222", lw=1.5))

ax.text(5, 3.35, "успешно завершил программу «От студента до гения»", ha="center", va="center", fontsize=12, color="#222222")
ax.text(5, 2.85, f"Индекс Гениальности: {student.get('индекс_гениальности', 800)} / 1000  |  Уровень: {student.get('уровень', 15)}",
        ha="center", va="center", fontsize=13, fontweight="bold", color="#111111")
ax.text(5, 2.30, f"Специализация: {student.get('специализация', 'Программист')}", ha="center", va="center", fontsize=11, color="#333333")

# Печать в углу
seal = patches.Circle((8.3, 1.3), 0.65, facecolor="#333333", edgecolor="black", lw=2)
ax.add_patch(seal)
ax.text(8.3, 1.3, "GENIUS\nAPPROVED", ha="center", va="center", fontsize=8, fontweight="bold", color="white")

today_str = datetime.now().strftime("%d.%m.%Y")
ax.text(1.2, 1.1, f"Дата выдачи: {today_str}", ha="left", va="center", fontsize=10, color="#333333")
ax.text(1.2, 0.75, "Подпись: Академия Python & AI", ha="left", va="center", fontsize=10, style="italic", color="#555555")

plt.tight_layout()
plt.savefig("assets/genius_certificate.png", dpi=150)
plt.show()
