from core.board.board import Board
from core.moves.moveGenerator import generate_moves
from core.moves.move import Move
from core.utils.coords import Coords
from core.moves.move_flags import MoveFlags
from core.pieces.pieceType import PieceType

def test_generated_moves_are_complete():
    board = Board()

    assert board.count_pieces() == 32

def test_simple_move():
  fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"

  board = Board.from_fen(fen)
  from_coords, to_coords = Coords.from_algebraic("e2"), Coords.from_algebraic("e4")
  piece = board.get_piece(from_coords)
  capturedPiece = board.get_piece(to_coords)
  boardStateBefore = board.board_state
  flags = MoveFlags()
  promotion_piece = None

  move = Move(from_coords, to_coords, piece, capturedPiece, boardStateBefore, flags, promotion_piece)

  board.apply_move(move)
  
  assert board.get_piece(Coords.from_algebraic("e4")).type == PieceType.PAWN
  assert board.get_piece(Coords.from_algebraic("e2")) is None

def test_capture_move():
  fen = "8/8/8/3p4/4P3/8/8/8 w - - 0 1"

  board = Board.from_fen(fen)
  from_coords, to_coords = Coords.from_algebraic("e4"), Coords.from_algebraic("d5")
  piece = board.get_piece(from_coords)
  capturedPiece = board.get_piece(to_coords)
  boardStateBefore = board.board_state
  flags = MoveFlags()
  promotion_piece = None

  move = Move(from_coords, to_coords, piece, capturedPiece, boardStateBefore, flags, promotion_piece)

  board.apply_move(move)
  
  assert board.get_piece(Coords.from_algebraic("e4")) is None
  assert board.get_piece(Coords.from_algebraic("d5")).type == PieceType.PAWN


def test_halfmove():
  fen = "8/8/8/8/8/8/4P3/8 w - - 15 1"

  board = Board.from_fen(fen)
  from_coords, to_coords = Coords.from_algebraic("e2"), Coords.from_algebraic("e4")
  piece = board.get_piece(from_coords)
  capturedPiece = board.get_piece(to_coords)
  boardStateBefore = board.board_state
  flags = MoveFlags()
  promotion_piece = None

  move = Move(from_coords, to_coords, piece, capturedPiece, boardStateBefore, flags, promotion_piece)

  board.apply_move(move)
  
  assert board.board_state.halfmove_clock == 0