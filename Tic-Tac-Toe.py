



def display_board(board):
    print()
    print("     |     |")
    print(f"  {board[0]}  |  {board[1]}  |  {board[2]}")
    print("_____|_____|_____")
    print("     |     |")
    print(f"  {board[3]}  |  {board[4]}  |  {board[5]}")
    print("_____|_____|_____")
    print("     |     |")
    print(f"  {board[6]}  |  {board[7]}  |  {board[8]}")
    print("     |     |")
    print()



def check_winner(board):

    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c]:
            if board[a] in ["X", "O"]:
                return board[a]

    return None



def check_draw(board):
    return all(position in ["X", "O"] for position in board)



def get_move(board, player):

    while True:
        try:
            position = int(input(f"Player {player}, choose a position (1-9): "))

            if position < 1 or position > 9:
                print("Invalid input! Choose a number between 1 and 9.")

            elif board[position - 1] in ["X", "O"]:
                print("Spot taken, try again.")

            else:
                return position - 1

        except ValueError:
            print("Invalid input! Please enter a number.")



def play_game():

    board = [str(i) for i in range(1, 10)]

    current_player = "X"

    print("\nWELCOME TO TIC-TAC-TOE!")

    display_board(board)

    while True:

        if current_player == "X":
            player = 1
        else:
            player = 2

        position = get_move(board, player)

        board[position] = current_player

        display_board(board)

        winner = check_winner(board)

        if winner:
            print(f"Player {player} ({winner}) wins!")
            break

        if check_draw(board):
            print("It's a draw!")
            break

        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"



def main():

    while True:

        play_game()

        while True:
            replay = input("Do you want to play again? Yes/No: ").strip().lower()

            if replay == "yes":
                break

            elif replay == "no":
                print("Thanks for playing!")
                return

            else:
                print("Invalid response. Please enter Yes or No.")

main()