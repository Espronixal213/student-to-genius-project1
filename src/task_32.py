import matplotlib.pyplot as plt
import os

os.makedirs("assets", exist_ok=True)

skill_graph = {
    "Основы Python": ["Алгоритмы", "Линейная алгебра", "Работа с данными"],
    "Алгоритмы": ["Оптимизация кода", "Машинное обучение"],
    "Линейная алгебра": ["Машинное обучение", "Нейросети"],
    "Работа с данными": ["Машинное обучение"],
    "Оптимизация кода": ["Стать Гением"],
    "Машинное обучение": ["Нейросети", "Стать Гением"],
    "Нейросети": ["Стать Гением"],
    "Стать Гением": []
}

coords = {
    "Основы Python": (0.1, 0.5),
    "Алгоритмы": (0.35, 0.8),
    "Линейная алгебра": (0.35, 0.5),
    "Работа с данными": (0.35, 0.2),
    "Оптимизация кода": (0.65, 0.8),
    "Машинное обучение": (0.65, 0.5),
    "Нейросети": (0.65, 0.2),
    "Стать Гением": (0.9, 0.5)
}

fig, ax = plt.subplots(figsize=(10, 5))
ax.axis('off')

for src, targets in skill_graph.items():
    x1, y1 = coords[src]
    for dst in targets:
        x2, y2 = coords[dst]
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color="#444444", lw=1.5, shrinkA=28, shrinkB=28))

for node, (x, y) in coords.items():
    bg = "#222222" if node in ["Основы Python", "Стать Гением"] else "#e0e0e0"
    fg = "white" if bg == "#222222" else "black"
    ax.text(x, y, node, ha="center", va="center", fontsize=9, fontweight="bold", color=fg,
            bbox=dict(boxstyle="round,pad=0.5", facecolor=bg, edgecolor="black", lw=1.2))

plt.title("Направленный граф зависимостей навыков", fontsize=12, fontweight="bold")
plt.tight_layout()
plt.savefig("assets/skill_graph.png", dpi=150)
plt.show()
