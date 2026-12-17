answers = ["а", "в", "а", "в", "а"]
scores = {"а": 3, "б": 2, "в": 3}
student["потенциал_гения"] = sum(scores.get(a, 1) for a in answers)
print(f"🧠 Потенциал гения: {student['потенциал_гения']} баллов")
