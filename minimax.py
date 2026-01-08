import math

def minimax(board, depth, is_maximizing, ai, human):
    if board.is_winner(ai):
        return 1
    if board.is_winner(human):
        return -1
    if board.is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for move in board.available_moves():
            board.board[move] = ai
            score = minimax(board, depth + 1, False, ai, human)
            board.board[move] = " "
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in board.available_moves():
            board.board[move] = human
            score = minimax(board, depth + 1, True, ai, human)
            board.board[move] = " "
            best_score = min(score, best_score)
        return best_score


def best_move(board, ai, human):
    best_score = -math.inf
    move = None
    for i in board.available_moves():
        board.board[i] = ai
        score = minimax(board, 0, False, ai, human)
        board.board[i] = " "
        if score > best_score:
            best_score = score
            move = i
    return move
