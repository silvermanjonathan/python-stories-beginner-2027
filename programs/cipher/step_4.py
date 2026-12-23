ALPHABET = "abcdefghijklmnopqrstuvwxyz"
KEYWORD = "fox"
message = "meet at noon"

coded = ""
i = 0
for ch in message:
    if ch in ALPHABET:
        slot = ALPHABET.find(ch)
        key = ALPHABET.find(KEYWORD[i % len(KEYWORD)])
        coded = coded + ALPHABET[(slot + key) % 26]
        i = i + 1
    else:
        coded = coded + ch

print(coded)
