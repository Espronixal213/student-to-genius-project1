import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
ax1.plot(days_history, level_history, color='#111111', lw=2, label='Уровень')
ax1.set_ylabel("Уровень")
ax1.grid(True, ls='--', alpha=0.5, color='#888888')
ax1.legend()

ax2.plot(days_history, xp_history, color='#555555', lw=1.5, label='Текущий XP')
ax2.set_xlabel("День")
ax2.set_ylabel("Опыт (XP)")
ax2.grid(True, ls='--', alpha=0.5, color='#888888')
ax2.legend()

plt.tight_layout()
plt.savefig("assets/semester_progress.png", dpi=150)
plt.show()
