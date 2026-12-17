from datetime import datetime
import os

os.makedirs("data", exist_ok=True)
def log_event(msg):
    with open("data/game_log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}\n")

student["характеристики"]["интеллект"] += 3
log_event("Интеллект увеличен на +3")
print("📝 Запись добавлена в data/game_log.txt")
