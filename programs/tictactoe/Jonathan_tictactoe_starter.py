# Tic tac toe: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 1:00  Let two players take turns.
# STEP 1  1:54 to 2:04  Check that the square is free.
# STEP 2  2:58 to 3:16  Count the turns yourself, so nobody loses a turn.
# STEP 3  4:10 to 4:21  Stop a player who types X or O.
# STEP 4  5:20 to 6:13  Look for three marks in a row.

def show(board):
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")


# STEP 4: PUT IN these 13 lines.
# def winner(board):
#     lines = [
#         [0, 1, 2], [3, 4, 5], [6, 7, 8],
#         [0, 3, ____], [1, 4, ____], [2, 5, ____],
#         [0, 4, ____], [2, 4, ____],
#     ]
#     for line in lines:
#         a = board[line[0]]
#         b = board[line[1]]
#         c = board[line[2]]
#         if a == b ____ b == c:
#             return ____
#     return ""


board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
marks = ["X", "O"]

# STEP 1: TAKE OUT these 5 lines.
for turn in range(____):
    show(board)
    player = marks[turn % ____]
    move = input(f"{player}, pick a square: ")
    board[int(move) ____] = player
# STEP 1: PUT IN these 8 lines.  STEP 2: TAKE OUT these 8 lines.
# for turn in range(9):
#     show(board)
#     player = marks[turn % 2]
#     move = input(f"{player}, pick a square: ")
#     if move ____ board:
#         board[int(move) - 1] = player
#     ____:
#         print("That square is taken.")
# STEP 2: PUT IN this line.
# turns = ____
# STEP 2: PUT IN this line.  STEP 4: TAKE OUT this line.
# while turns < ____:
# STEP 4: PUT IN this line.
# while turns < 9 and ____(board) == "":
    # STEP 2: PUT IN these 3 lines.
    # show(board)
    # player = marks[turns % 2]
    # move = input(f"{player}, pick a square: ")
    # STEP 2: PUT IN these 5 lines.  STEP 3: TAKE OUT these 5 lines.
    # if move in board:
    #     board[int(move) - 1] = player
    #     turns = turns ____
    # else:
    #     print("Not a free square. Try again.")
    # STEP 3: PUT IN these 7 lines.
    # if move == "X" ____ move == "O":
    #     print("Type a number, not a mark.")
    # elif move in board:
    #     board[int(move) - 1] = player
    #     turns = turns + 1
    # else:
    #     print("Not a free square. Try again.")

show(board)
# STEP 4: PUT IN these 4 lines.
# if winner(board) == "":
#     print("It is a draw.")
# else:
#     print(f"{winner(board)} wins!")
