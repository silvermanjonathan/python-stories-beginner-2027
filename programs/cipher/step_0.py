ALPHABET = "abcdefghijklmnopqrstuvwxyz"
KEY = 3
message = "cab"

coded = ""
for ch in message:
    slot = ALPHABET.find(ch)
    coded = coded + ALPHABET[slot + KEY]

print(coded)
