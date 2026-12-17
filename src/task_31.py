sorted_topics = sorted(knowledge_base.keys())

def binary_search_topic(topics_list, target):
    left, right = 0, len(topics_list) - 1
    steps = 0
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        if topics_list[mid] == target:
            return mid, steps
        elif topics_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, steps

for query in ["Рекурсия", "Python", "Алгоритмы"]:
    idx, steps = binary_search_topic(sorted_topics, query)
    if idx != -1:
        print(f"✅ Тема «{query}» найдена за {steps} шага(ов), уровень: {knowledge_base[query]}/100")
    else:
        print(f"❌ Тема «{query}» не найдена (проверено за {steps} шага(ов))")
