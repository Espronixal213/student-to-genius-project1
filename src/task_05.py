import matplotlib.pyplot as plt
import os

os.makedirs("assets", exist_ok=True)
stats = student["характеристики"]
names = [k.capitalize() for k in stats.keys()]
values = list(stats.values())

plt.figure(figsize=(7, 4))
bars = plt.bar(names, values, color=['#2b2b2b', '#666666', '#9e9e9e'], edgecolor='black')
plt.title("Начальные характеристики студента", fontweight='bold')
plt.ylim(0, max(values) + 3)
plt.grid(axis='y', linestyle='--', alpha=0.5, color='#888888')
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.3, int(yval), ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig("assets/stats_chart.png", dpi=150)
plt.show()
