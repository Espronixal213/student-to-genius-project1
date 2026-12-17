from typing import Dict, List, Any

def calculate_xp_optimized(level: int) -> int:
    """Вычисляет количество опыта (XP), необходимое для достижения следующего уровня."""
    if level < 1:
        raise ValueError("Уровень должен быть положительным целым числом.")
    return round(100 * (level ** 1.5))

def get_top_skills(skills: Dict[str, int], top_n: int = 3) -> List[tuple]:
    """Возвращает топ-N наиболее прокачанных навыков студента."""
    return sorted(skills.items(), key=lambda x: x[1], reverse=True)[:top_n]

def build_final_report(profile: Dict[str, Any]) -> str:
    """Формирует текстовый отчёт о прогрессе студента."""
    top_3 = ", ".join(f"{k} ({v}%)" for k, v in get_top_skills(profile.get("навыки", {})))
    return f"Отчёт: {profile.get('имя')} | Уровень {profile.get('уровень')} | Топ навыков: {top_3}"

print("♻️ Проверка отрефакторенных функций с type hints и docstrings:")
print(" ", build_final_report(student))
