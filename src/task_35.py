import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(7, 4.8))
ax.set_xlim(0, inventory.cols)
ax.set_ylim(0, inventory.rows)
ax.invert_yaxis()

# Пустые ячейки сетки
for r in range(inventory.rows):
    for c in range(inventory.cols):
        ax.add_patch(patches.Rectangle((c, r), 1, 1, facecolor="#f2f2f2", edgecolor="#999999", lw=1))

# Предметы в оттенках серого
shades = ["#333333", "#666666", "#8c8c8c", "#b3b3b3"]
for idx, (tool, r, c) in enumerate(inventory.items):
    bg = shades[idx % len(shades)]
    fg = "white" if idx < 2 else "black"
    rect = patches.FancyBboxPatch((c + 0.06, r + 0.06), tool.width - 0.12, tool.height - 0.12,
                                  boxstyle="round,pad=0.04", facecolor=bg, edgecolor="black", lw=1.8)
    ax.add_patch(rect)
    ax.text(c + tool.width / 2, r + tool.height / 2, f"{tool.name}\n({tool.width}x{tool.height})",
            ha="center", va="center", color=fg, fontsize=8.5, fontweight="bold")

ax.set_xticks(range(inventory.cols + 1))
ax.set_yticks(range(inventory.rows + 1))
ax.set_title("RPG-сетка инвентаря студента (4x6)", fontsize=12, fontweight="bold")
plt.tight_layout()
plt.savefig("assets/inventory_grid.png", dpi=150)
plt.show()
