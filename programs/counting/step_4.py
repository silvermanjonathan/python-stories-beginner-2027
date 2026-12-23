message = "MEET AT NOON"

counts = {}
for ch in message:
    if ch in counts:
        counts[ch] = counts[ch] + 1
    else:
        counts[ch] = 1

for ch in counts:
    print(f"{ch}: {counts[ch]}")
