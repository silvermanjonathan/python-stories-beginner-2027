message = "MEET AT NOON"

counts = {}
for ch in message:
    counts[ch] = counts[ch] + 1

for ch in counts:
    print(f"{ch}: {counts[ch]}")
