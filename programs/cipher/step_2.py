ALPHABET = "abcdefghijklmnopqrstuvwxyz"
KEY = 3
message = "meet at noon"

coded = ""
for ch in message:
    if ch in ALPHABET:
        slot = ALPHABET.find(ch)
        coded = coded + ALPHABET[(slot + KEY) % 26]
    else:
        coded = coded + ch

print(coded)
