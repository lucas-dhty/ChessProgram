from core.board.board import Board
from core.moves.moveGenerator import generate_moves, print_moves
from core.pieces.pieceType import PieceType

board = Board()

moves = generate_moves(board)

print_moves(moves)

board.print_board()

while True:
  row = int(input("Row :"))
  col = int(input("Col :"))
  if (board.squares[row][col] != None):
    match board.squares[row][col].type:
      case PieceType.PAWN:
        print("p ")
      case PieceType.ROOK:
        print("r ")
      case PieceType.QUEEN:
        print("q ")
      case PieceType.KING:
        print("k ")
      case PieceType.KNIGHT:
        print("n ")
      case PieceType.BISHOP:
        print("b ")