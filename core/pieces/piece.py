from core.pieces.pieceType import PieceType
from core.utils.color import Color

class Piece:
    """
    Represent a piece of the board

    Attributes:
      type: type of the piece among Rook, Knight, Bishop, Queen, King, Pawn
      color: Color of the piece
    """
    def __init__(self, piece_type: PieceType, color: Color):
        self.type = piece_type
        self.color = color