def safe_parse_int(raw_val, min_v=1, max_v=10):
    try:
        num = int(raw_val)
        if min_v <= num <= max_v:
            return num
    except ValueError:
        pass
    return None

for test in ["abc", "-5", "7"]:
    print(f"Ввод '{test}' -> результат: {safe_parse_int(test)}")
