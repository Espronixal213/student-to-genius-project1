import random
import matplotlib.pyplot as plt

strategies = {
    "Интенсив": {"xp": (30, 50), "burnout": 0.25},
    "Баланс": {"xp": (20, 35), "burnout": 0.05},
    "Чилл": {"xp": (10, 22), "burnout": 0.0}
}
simulation_records = []
results = {k: [] for k in strategies}

for name, cfg in strategies.items():
    for sim_id in range(1, 1001):
        lvl, xp = 1, 0
        for _ in range(100):
            if random.random() < cfg["burnout"]:
                xp = int(xp * 0.85)
                continue
            xp += random.randint(*cfg["xp"])
            while xp >= round(100 * (lvl ** 1.5)):
                xp -= round(100 * (lvl ** 1.5))
                lvl += 1
        results[name].append(lvl)
        simulation_records.append({"simulation_id": sim_id, "strategy": name, "final_level": lvl})

plt.figure(figsize=(8, 4.5))
for (name, lvls), col, hatch in zip(results.items(), ['#1f1f1f', '#757575', '#bdbdbd'], ['', '//', '..']):
    print(f"• {name}: средний уровень = {sum(lvls)/len(lvls):.2f}")
    plt.hist(lvls, bins=12, alpha=0.75, label=name, color=col, edgecolor='black', hatch=hatch)

plt.title("Сравнение стратегий (1000 симуляций)", fontweight='bold')
plt.xlabel("Финальный уровень")
plt.ylabel("Частота")
plt.legend()
plt.tight_layout()
plt.savefig("assets/strategies_comparison.png", dpi=150)
plt.show()
