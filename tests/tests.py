from core.board.board import Board
from core.moves.moveGenerator import generate_moves, print_moves
from core.pieces.pieceType import PieceType

board = Board()

moves = generate_moves(board)

print_moves(moves)

board.print_stats()

board = Board.from_fen("r1bqkbnr/pppp1ppp/2n5/4p3/3P4/5N2/PPP1PPPP/RNBQKB1R b KQkq - 1 3")

print(board.board_to_fen())
