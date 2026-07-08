from core.utils.coords import Coords
from core.pieces.piece import Piece
from core.pieces.pieceType import PieceType
from core.moves.board_state_snapshot import BoardStateSnapshot
from core.moves.move_flags import MoveFlags

class Move:
  """
  Represent a move, by containing the data needed to return on the board before moving 

  Attributes:
    from_coords: Initial coordinates of the piece before moving
    to_coords: Final coordinates of the piece after moving
    piece: The moved piece
    capturedPiece: The piece type captured by the moved piece (if exists)
    boardStateBefore: Some data of the board before moving (castling rights, en-passant square, half-move clock)
    flags: Booleans of different type of move (castle,promotion, en-passant)
    promotion_piece: The promoted piece type (if exists) 
  """

  def __init__(self, from_coords: Coords, to_coords: Coords, piece: Piece, capturedPiece: PieceType|None, boardStateBefore: BoardStateSnapshot, flags: MoveFlags, promotion_piece: PieceType|None):
    self.from_coords: Coords = from_coords
    self.to_coords: Coords = to_coords
    self.piece: Piece = piece
    self.capturedPiece: PieceType|None = capturedPiece
    self.boardStateBefore: BoardStateSnapshot = boardStateBefore
    self.flags: MoveFlags = flags
    self.promotion_piece: PieceType|None = promotion_piece