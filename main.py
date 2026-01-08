from board import Board
from minimax import best_move

def play_game():
    board = Board()
    human = "X"
    ai = "O"

    print("Welcome to Tic-Tac-Toe AI!")
    print("You are X, AI is O")
    board.display()

    while True:
        move = int(input("Enter your move (0-8): "))
        if not board.make_move(move, human):
            print("Invalid move, try again!")
            continue

        board.display()

        if board.is_winner(human):
            print("🎉 You win!")
            break
        if board.is_draw():
            print("It's a draw!")
            break

        print("AI is thinking...")
        ai_move = best_move(board, ai, human)
        board.make_move(ai_move, ai)
        board.display()

        if board.is_winner(ai):
            print("🤖 AI wins!")
            break
        if board.is_draw():
            print("It's a draw!")
            break


if __name__ == "__main__":
    play_game()
