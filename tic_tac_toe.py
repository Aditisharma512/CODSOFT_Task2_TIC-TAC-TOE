# tic_tac_toe.py
import math

HUMAN = "X"
AI = "O"

def check_winner(board):
    win_combinations = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for a,b,c in win_combinations:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None

def check_draw(board):
    return all(cell != "" for cell in board)

def minimax(board, is_maximizing, alpha=-math.inf, beta=math.inf):
    winner = check_winner(board)
    if winner == AI:
        return 1
    elif winner == HUMAN:
        return -1
    elif check_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = AI
                score = minimax(board, False, alpha, beta)
                board[i] = ""
                best_score = max(score, best_score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = HUMAN
                score = minimax(board, True, alpha, beta)
                board[i] = ""
                best_score = min(score, best_score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
        return best_score

def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == "":
            board[i] = AI
            score = minimax(board, False)
            board[i] = ""
            if score > best_score:
                best_score = score
                move = i
    return move
