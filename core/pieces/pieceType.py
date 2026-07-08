from enum import Enum

class PieceType(Enum):
    """
    Represent the type of a piece among Rook, Knight, Bishop, Queen, King, Pawn
    """
    PAWN = 1
    KNIGHT = 2
    BISHOP = 3
    ROOK = 4
    QUEEN = 5
    KING = 6