message = "MEET AT NOON"

e_count = 0
for ch in message:
    if ch == "E":
        e_count = e_count + 1

print(f"E: {e_count}")
