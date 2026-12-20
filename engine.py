import chess

board = chess.Board()

for move in board.legal_moves:
    board.push(move)
    print(board)
    board.pop()