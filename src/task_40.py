great_minds = {
    "Альберт Эйнштейн": 980,
    "Никола Тесла": 950,
    "Алан Тьюринг": 930,
    "Ада Лавлейс": 890,
    "Линус Торвальдс": 860
}

student_idx = student.get("индекс_гениальности", 750)
print(f"⚖️ Сравнение индекса студента ({student_idx}) с Великими умами:")
for name, idx in great_minds.items():
    similarity = min(100.0, (student_idx / idx) * 100)
    diff = idx - student_idx
    status = f"догнать: {diff} б." if diff > 0 else "превзошел!"
    print(f"  • {name:<20} ({idx}): близость {similarity:5.1f}% ({status})")
