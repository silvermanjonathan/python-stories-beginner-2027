message = "MEET AT NOON"

counts = {}
for ch in message:
    counts[ch] = counts.get(ch, 0) + 1

for ch in counts:
    print(f"{ch}: {counts[ch]}")
