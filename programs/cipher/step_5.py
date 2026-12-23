ALPHABET = "abcdefghijklmnopqrstuvwxyz"
KEYWORD = "fox"


def shift(message, direction):
    out = ""
    i = 0
    for ch in message:
        if ch in ALPHABET:
            slot = ALPHABET.find(ch)
            key = ALPHABET.find(KEYWORD[i % len(KEYWORD)])
            out = out + ALPHABET[(slot + key * direction) % 26]
            i = i + 1
        else:
            out = out + ch
    return out


coded = shift("meet at noon", 1)
print(coded)
print(shift(coded, -1))
