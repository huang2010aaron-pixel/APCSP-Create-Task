def main():
    valid = 0
    while valid == 0:
        player1 = input("Player 1: ")
        player2 = input("Player 2: ")
        if player1 == player2:
            print("Those are the same names")
        else:
            valid = 1
    again = "y"
    while (again == "y") or (again == "yes"):
        winner = 0
        turn = player1
        board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        draw(board, player1, player2)
        while winner == 0:
            move(board, turn)
            draw(board, player1, player2)
            winner = win(board, turn)
            if turn == player1:
                turn = player2
            else:
                turn = player1
        valid = 0
        if winner == "tie":
            print("The game ended in a tie!")
        else:
            print(f"congrats, {winner} won!")
        while valid == 0:
            again = input("Would you like to play another game?(y/n): ")
            if (again == "y" or again == "yes") or (again == "n" or again == "no"):
                valid = 1
            else:
                print("type yes or no")
        valid = 0
        temporaryplayer1 = player1
        player1 = player2
        player2 = temporaryplayer1

def draw(board, player1, player2):
    for row in board:
        for space in row:
            if space == 0:
                print("⚫", end = " ")
            elif space == player1:
                print("❌", end = " ")
            elif space == player2:
                print("⭕", end = " ")
        print("\n")

def move(board, turn):
    valid = 0
    while valid == 0:
        playerinput = input(f"It is {turn}'s turn: ")
        if len(playerinput) == 3:
            if (playerinput[0] == "1" or playerinput[0] == "2" or playerinput[0] == "3") and playerinput[1] == " " and (playerinput[2] == "1" or playerinput[2] == "2" or playerinput[2] == "3"):
                playerrow = int(playerinput[0])
                playercolumn = int(playerinput[2])
                if board[playerrow - 1][playercolumn - 1] == 0:
                    valid = 1
                else:
                    print("that space has been taken")
            else:
                print("not formatted correctly, type in form (row column)")
        else:
            print("not formatted correctly, type in form (row column)")
    board[playerrow - 1][playercolumn - 1] = turn

def win(board, turn):
    for checkedcolumn in range(3):
        won = 0
        for checkedrow in range(3):
            if board[checkedrow][checkedcolumn] == turn:
                won += 1
        if won == 3:
            return turn
    for checkedrow in range(3):
        won = 0
        for checkedcolumn in range(3):
            if board[checkedrow][checkedcolumn] == turn:
                won += 1
        if won == 3:
            return turn
    if board[0][0] == turn and board[1][1] == turn and board[2][2] == turn:
        return turn
    if board[2][0] == turn and board[1][1] == turn and board[0][2] == turn:
        return turn
    tie = 0
    for checkedrow in range(3):
        for checkedcolumn in range(3):
            if board[checkedrow][checkedcolumn] != 0:
                tie += 1
    if tie == 9:
        return "tie"

    return 0

main()
