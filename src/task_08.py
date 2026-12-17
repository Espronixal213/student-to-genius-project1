from datetime import datetime

def add_diary_entry(profile, text, date_str=None):
    dt = date_str or datetime.now().strftime("%Y-%m-%d %H:%M")
    profile["дневник"].append(f"[{dt}] {text}")

for i in range(1, 7):
    add_diary_entry(student, f"Учебное событие №{i}", f"2026-09-0{i} 12:00")

save_profile(student)
print("📖 Последние 5 записей дневника:")
for line in student["дневник"][-5:]:
    print(" ", line)
