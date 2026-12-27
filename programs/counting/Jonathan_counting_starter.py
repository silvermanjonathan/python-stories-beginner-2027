# Letter counter: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:56  Count the E's in a message.
# STEP 1  1:15 to 1:33  Count the T's and the O's too.
# STEP 2  1:59 to 3:07  Use one list with 26 zeros, one for each letter.
# STEP 3  3:54 to 4:43  Use a dictionary, so the letter itself is the label. The program will stop with an error.
# STEP 4  5:32 to 5:41  Check if the letter is in the dictionary before you add to it.
# STEP 5  6:39 to 6:43  Do the same thing in one line.

message = "MEET AT NOON"
# STEP 2: PUT IN this line.  STEP 3: TAKE OUT this line.
# ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# STEP 2: TAKE OUT this line.
e_count = ____
# STEP 1: PUT IN these 2 lines.  STEP 2: TAKE OUT these 2 lines.
# t_count = ____
# o_count = 0
# STEP 2: TAKE OUT these 3 lines.
for ch in ____:
    if ch ____ "E":
        e_count = e_count ____
    # STEP 1: PUT IN these 4 lines.  STEP 2: TAKE OUT these 4 lines.
    # if ch == ____:
    #     t_count = t_count + 1
    # if ch == "O":
    #     o_count = ____

# STEP 2: TAKE OUT this line.
print(f"E: {e_count}")
# STEP 1: PUT IN these 2 lines.  STEP 2: TAKE OUT these 2 lines.
# print(f"T: {t_count}")
# print(f"O: {o_count}")
# STEP 2: PUT IN these 7 lines.  STEP 3: TAKE OUT these 7 lines.
# counts = [0] * ____
# for ch in message:
#     slot = ALPHABET.____(ch)
#     counts[slot] = counts[____] + 1

# for slot in range(26):
#     if counts[slot] > ____:
#         print(f"{ALPHABET[slot]}: {counts[slot]}")

# STEP 3: PUT IN this line.
# counts = ____
# STEP 3: PUT IN these 2 lines.  STEP 4: TAKE OUT these 2 lines.
# for ch in message:
#     counts[ch] = counts[____] + 1
# STEP 4: PUT IN these 5 lines.  STEP 5: TAKE OUT these 5 lines.
# for ch in message:
#     if ch ____ counts:
#         counts[ch] = counts[ch] + 1
#     else:
#         counts[ch] = ____
# STEP 5: PUT IN these 2 lines.
# for ch in message:
#     counts[ch] = counts.____(ch, ____) + 1

# STEP 3: PUT IN these 2 lines.
# for ch in counts:
#     print(f"{ch}: {counts[ch]}")
