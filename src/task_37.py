if 'student' not in globals():
    student = {"имя": "Алексей", "уровень": 15, "опыт": 250, "характеристики": {"интеллект": 22, "креативность": 18, "упорство": 19}, "достижения": ["Первый шаг", "Светлая голова"], "навыки": {"Python": 90, "Алгоритмы": 80, "Анализ данных": 85, "ML": 75}}
if 'knowledge_base' not in globals():
    knowledge_base = {"Python": 90, "Алгоритмы": 80, "Анализ данных": 85, "ML": 75}

def generate_final_project(profile, kb):
    stats = profile.get("характеристики", {"интеллект": 10, "креативность": 10, "упорство": 10})
    top_stat = max(stats, key=stats.get)
    top_skill = max(kb, key=kb.get) if kb else "Python"
    
    themes = {
        "интеллект": "Интеллектуальный движок анализа и прогнозирования",
        "креативность": "Интерактивный генеративный симулятор",
        "упорство": "Отказоустойчивая высоконагруженная платформа"
    }
    
    project_idea = f"{themes.get(top_stat, 'Умная система')} на базе технологии «{top_skill}»"
    profile["финальный_проект"] = project_idea
    print(f"💡 Ведущая характеристика: {top_stat} ({stats[top_stat]}), сильнейший навык: {top_skill}")
    print(f"🚀 Идея финального проекта: «{project_idea}»")
    return project_idea

generate_final_project(student, knowledge_base)
