import chess
import random

games = 100

def random_move(board):
    return random.choice(list(board.legal_moves))

white_wins = 0
black_wins = 0
draws = 0
moves = 0

for i in range(games):
    board = chess.Board()
    while not board.is_game_over():
        move = random_move(board)
        board.push(move)
    moves += len(board.move_stack)
    win = board.result()
    if win == "1-0":
        white_wins += 1
    elif win == "0-1":
        black_wins += 1
    else:
        draws += 1


print(f"Games Played: {games}")
print(f"White Wins: {white_wins}")
print(f"Black Wins: {black_wins}")
print(f"Draws: {draws}")
print(f"Average Plies: {moves / games}")