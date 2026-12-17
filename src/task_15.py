import matplotlib.pyplot as plt
import os

os.makedirs("assets", exist_ok=True)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.axis('off')

nodes = [
    (0.5, 0.85, "Выбор пути", "#222222", "white"),
    (0.2, 0.50, "Код и логика", "#666666", "white"),
    (0.5, 0.50, "Дизайн", "#888888", "black"),
    (0.8, 0.50, "Аналитика", "#aaaaaa", "black"),
    (0.2, 0.15, "Программист (x1.3)", "#e0e0e0", "black"),
    (0.5, 0.15, "Дизайнер (x1.2)", "#e0e0e0", "black"),
    (0.8, 0.15, "Аналитик (x1.25)", "#e0e0e0", "black")
]
for (x1, y1), (x2, y2) in [((0.5,0.85),(0.2,0.5)),((0.5,0.85),(0.5,0.5)),((0.5,0.85),(0.8,0.5)),((0.2,0.5),(0.2,0.15)),((0.5,0.5),(0.5,0.15)),((0.8,0.5),(0.8,0.15))]:
    ax.plot([x1, x2], [y1, y2], color='#333333', lw=1.5)
for x, y, txt, bg, fg in nodes:
    ax.text(x, y, txt, ha='center', va='center', color=fg, fontweight='bold', bbox=dict(boxstyle='round,pad=0.5', fc=bg, ec='black'))

plt.title("Дерево решений специализаций", fontweight='bold')
plt.tight_layout()
plt.savefig("assets/decision_tree.png", dpi=150)
plt.show()
