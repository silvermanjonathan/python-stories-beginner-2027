ALPHABET = "abcdefghijklmnopqrstuvwxyz"
KEY = 3
message = "meet at noon"

coded = ""
for ch in message:
    slot = ALPHABET.find(ch)
    coded = coded + ALPHABET[(slot + KEY) % 26]

print(coded)
