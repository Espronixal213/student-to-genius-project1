def calculate_genius_index(profile):
    stats = profile.get("характеристики", {"интеллект": 10, "креативность": 10, "упорство": 10})
    skills = profile.get("навыки", {"Python": 50})
    achievements = profile.get("достижения", [])
    
    # Вклад характеристик (макс ~300)
    stats_score = min(300, sum(stats.values()) * 4.5)
    # Вклад навыков (макс ~350)
    avg_skill = sum(skills.values()) / max(1, len(skills))
    skills_score = (avg_skill / 100) * 350
    # Вклад уровня и достижений (макс ~250)
    lvl_ach_score = min(250, profile.get("уровень", 1) * 12 + len(achievements) * 20)
    # Вклад защиты проекта (макс 100)
    defense_score = profile.get("балл_защиты", 75)
    
    total_index = int(min(1000, round(stats_score + skills_score + lvl_ach_score + defense_score)))
    profile["индекс_гениальности"] = total_index
    print(f"🧠 ИНДЕКС ГЕНИАЛЬНОСТИ СТУДЕНТА: {total_index} / 1000")
    return total_index

calculate_genius_index(student)
