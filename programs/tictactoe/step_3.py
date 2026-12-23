def show(board):
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")


board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
marks = ["X", "O"]

turns = 0
while turns < 9:
    show(board)
    player = marks[turns % 2]
    move = input(f"{player}, pick a square: ")
    if move == "X" or move == "O":
        print("Type a number, not a mark.")
    elif move in board:
        board[int(move) - 1] = player
        turns = turns + 1
    else:
        print("Not a free square. Try again.")

show(board)
