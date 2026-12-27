# Secret code: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:38  Slide every letter three places.
# STEP 1  0:50 to 0:51  Try a word with a Z in it. The program will stop with an error.
# STEP 2  1:39 to 1:41  Go back to A after Z.
# STEP 3  1:57 to 1:59  Try a sentence with spaces in it.
# STEP 4  2:52 to 3:06  Slide only the letters.
# STEP 5  3:35 to 4:30  Use a secret word, so each letter slides by a different amount. The program will stop with an error.
# STEP 6  5:29 to 5:32  Go back to the start of the secret word when it runs out.
# STEP 7  6:00 to 7:20  Write one function that can hide a message and read it.

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
# STEP 5: TAKE OUT this line.
KEY = ____
# STEP 5: PUT IN this line.
# KEYWORD = "____"
# STEP 1: TAKE OUT this line.
message = "cab"
# STEP 1: PUT IN this line.  STEP 3: TAKE OUT this line.
# message = "____"
# STEP 3: PUT IN this line.  STEP 7: TAKE OUT this line.
# message = "____"

# STEP 7: TAKE OUT this line.
coded = ""
# STEP 5: PUT IN this line.  STEP 7: TAKE OUT this line.
# i = ____
# STEP 2: TAKE OUT these 3 lines.
for ch in message:
    slot = ALPHABET.____(ch)
    coded = coded + ALPHABET[slot + ____]
# STEP 2: PUT IN these 3 lines.  STEP 4: TAKE OUT these 3 lines.
# for ch in message:
#     slot = ALPHABET.find(ch)
#     coded = coded + ALPHABET[(slot + KEY) % ____]
# STEP 4: PUT IN this line.  STEP 7: TAKE OUT this line.
# for ch in message:
    # STEP 4: PUT IN these 5 lines.  STEP 5: TAKE OUT these 5 lines.
    # if ch ____ ALPHABET:
    #     slot = ALPHABET.find(ch)
    #     coded = coded + ALPHABET[(slot + KEY) % 26]
    # ____:
    #     coded = coded + ____
    # STEP 5: PUT IN these 2 lines.  STEP 7: TAKE OUT these 2 lines.
    # if ch in ALPHABET:
    #     slot = ALPHABET.find(ch)
        # STEP 5: PUT IN this line.  STEP 6: TAKE OUT this line.
        # key = ALPHABET.find(KEYWORD[____])
        # STEP 6: PUT IN this line.  STEP 7: TAKE OUT this line.
        # key = ALPHABET.find(KEYWORD[i % len(____)])
    # STEP 5: PUT IN these 4 lines.  STEP 7: TAKE OUT these 4 lines.
    #     coded = coded + ALPHABET[(slot + ____) % 26]
    #     i = i ____
    # else:
    #     coded = coded + ch


# STEP 7: PUT IN these 13 lines.
# def shift(____, ____):
#     out = ""
#     i = 0
#     for ch in message:
#         if ch in ALPHABET:
#             slot = ALPHABET.find(ch)
#             key = ALPHABET.find(KEYWORD[i % len(KEYWORD)])
#             out = out + ALPHABET[(slot + key * ____) % 26]
#             i = i + 1
#         else:
#             out = out + ch
#     ____ out


# coded = shift("meet at noon", ____)
print(coded)
# STEP 7: PUT IN this line.
# print(shift(coded, ____))
