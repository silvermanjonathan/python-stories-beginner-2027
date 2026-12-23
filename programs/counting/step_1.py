message = "MEET AT NOON"

e_count = 0
t_count = 0
o_count = 0
for ch in message:
    if ch == "E":
        e_count = e_count + 1
    if ch == "T":
        t_count = t_count + 1
    if ch == "O":
        o_count = o_count + 1

print(f"E: {e_count}")
print(f"T: {t_count}")
print(f"O: {o_count}")
