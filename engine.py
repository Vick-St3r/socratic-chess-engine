import chess
import random

MATE_SCORE = 100000000
board = chess.Board()

piece_values = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900
}

def material(board, color):
    total = 0

    for piece, value in piece_values.items():
        total += len(board.pieces(piece, color)) * value

    return total

def evaluate(board):
    if board.is_checkmate():
        if board.turn == chess.WHITE:
            return -MATE_SCORE
        else:
            return MATE_SCORE
    elif board.is_stalemate() or board.is_insufficient_material() or board.is_seventyfive_moves() or board.is_fivefold_repetition():
        return 0

    evaluation = material(board, chess.WHITE) - material(board, chess.BLACK)
    return evaluation

# print("white: ", material(board, chess.WHITE), "black: ", material(board, chess.BLACK), 
#       "evaluation: ", evaluate(board))

def best_move(board):
    best_move = None
    color = board.turn
    if color == chess.WHITE:
        best_score = float("-inf")
    if color == chess.BLACK:
        best_score = float("inf")

    for move in board.legal_moves:
        board.push(move)
        score = evaluate(board)
        if color == chess.WHITE:
            if score > best_score:
                best_score = score
                best_move = move
        if color == chess.BLACK:
            if score < best_score:
                best_score = score
                best_move = move
        board.pop()

    return best_move

def random_move(board):
    return random.choice(list(board.legal_moves))

greedy_wins = 0
random_wins = 0
draws = 0
moves = 0
for i in range(100):
    board = chess.Board()

    greedy_color = chess.WHITE if i % 2 == 0 else chess.BLACK

    while not board.is_game_over():
        if board.turn == greedy_color:
            move = best_move(board)
        else:
            move = random_move(board)
    
        board.push(move)

    win = board.result()
    moves += len(board.move_stack)
    if win == "1-0" and greedy_color == chess.WHITE:
        greedy_wins += 1
    elif win == "0-1" and greedy_color == chess.BLACK:
        greedy_wins += 1
    elif win == "1/2-1/2":
        draws += 1
    if win == "1-0" and greedy_color == chess.BLACK:
        random_wins += 1
    elif win == "0-1" and greedy_color == chess.WHITE:
        random_wins += 1

print("Greedy wins: ", greedy_wins)
print("Random wins: ", random_wins) 
print("Draws: ", draws)
print("Average plies: ", moves / 100)