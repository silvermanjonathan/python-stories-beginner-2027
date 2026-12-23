def show(board):
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")


board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
marks = ["X", "O"]

for turn in range(9):
    show(board)
    player = marks[turn % 2]
    move = input(f"{player}, pick a square: ")
    if move in board:
        board[int(move) - 1] = player
    else:
        print("That square is taken.")

show(board)
