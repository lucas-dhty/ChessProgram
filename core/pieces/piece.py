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

    def piece_to_char(self):
      char = ""
      match self.type:
        case PieceType.PAWN:
          char = "p"
        case PieceType.ROOK:
          char = "r"
        case PieceType.KNIGHT:
          char = "n"
        case PieceType.BISHOP:
          char = "b"
        case PieceType.QUEEN:
          char = "q"
        case PieceType.KING:
          char = "k"
      
      return char.upper() if self.color == Color.WHITE else char