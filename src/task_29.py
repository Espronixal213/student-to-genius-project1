if 'knowledge_base' not in globals():
    knowledge_base = {
        "Переменные и типы данных": 85, "Условные операторы": 90, "Циклы for и while": 80,
        "Функции": 75, "Списки и кортежи": 88, "Словари и множества": 82,
        "Работа с файлами": 70, "Исключения": 65, "ООП": 40, "Сортировки": 55,
        "Бинарный поиск": 60, "Рекурсия": 45, "Big O": 50, "NumPy": 35,
        "Pandas": 60, "Matplotlib": 72, "Git": 78, "REST API": 50, "Regex": 30, "SQL": 40
    }

def find_knowledge_gaps(kb, threshold=50):
    gaps = [(topic, score) for topic, score in kb.items() if score < threshold]
    return sorted(gaps, key=lambda item: item[1])

gaps_list = find_knowledge_gaps(knowledge_base)
print("🔍 Найденные пробелы в знаниях (< 50):")
for topic, score in gaps_list:
    print(f"  • {topic}: {score}/100")
