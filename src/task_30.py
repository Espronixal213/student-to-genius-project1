def bubble_sort_skills(kb):
    items = list(kb.items())
    n = len(items)
    for i in range(n):
        for j in range(0, n - i - 1):
            if items[j][1] > items[j + 1][1]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items

sorted_skills = bubble_sort_skills(knowledge_base)
print("📊 Навыки после сортировки пузырьком (по возрастанию):")
for topic, score in sorted_skills[:6]:
    print(f"  • {topic}: {score}/100")
print("  ...")
for topic, score in sorted_skills[-3:]:
    print(f"  • {topic}: {score}/100")
