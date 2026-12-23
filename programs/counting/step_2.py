message = "MEET AT NOON"
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

counts = [0] * 26
for ch in message:
    slot = ALPHABET.find(ch)
    counts[slot] = counts[slot] + 1

for slot in range(26):
    if counts[slot] > 0:
        print(f"{ALPHABET[slot]}: {counts[slot]}")
