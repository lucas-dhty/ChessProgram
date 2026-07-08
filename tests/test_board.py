from core.board.board import Board
from core.pieces.pieceType import PieceType
from core.utils.color import Color
from core.moves.move import Move
from core.utils.coords import Coords
from core.moves.move_flags import MoveFlags

def test_initial_board_contains_32_pieces():
  board = Board()

  assert board.count_pieces() == 32


def test_from_fen_simple_position():
  board = Board.from_fen("8/8/8/3N4/8/8/8/4k3 b - - 15 42")

  assert board.squares[3][3].type == PieceType.KNIGHT
  assert board.squares[3][3].color == Color.WHITE

  assert board.squares[7][4].type == PieceType.KING
  assert board.squares[7][4].color == Color.BLACK

  assert board.side_to_move == Color.BLACK
  assert board.board_state.halfmove_clock == 15
  assert board.fullmove_number == 42

def test_apply_undo():
  fen = "8/8/8/3p4/4P3/8/8/8 w - - 0 1"

  board = Board.from_fen(fen)
  original = board.copy()

  from_coords, to_coords = Coords.from_algebraic("e4"), Coords.from_algebraic("d5")
  piece = board.get_piece(from_coords)
  capturedPiece = board.get_piece(to_coords)
  boardStateBefore = board.board_state
  flags = MoveFlags()
  promotion_piece = None

  move = Move(from_coords, to_coords, piece, capturedPiece, boardStateBefore, flags, promotion_piece)

  board.apply_move(move)
  board.undo_move(move)

  assert board.board_to_fen() == original.board_to_fen()

  

