import json
import os

os.makedirs("data", exist_ok=True)
def save_profile(profile, path="data/student_profile.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(profile, f, ensure_ascii=False, indent=4)

def load_profile(path="data/student_profile.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

save_profile(student)
print("💾 Профиль сохранен и проверен:", load_profile()["имя"])
