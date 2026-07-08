from dataclasses import dataclass
from core.utils.coords import Coords

@dataclass(frozen=True)
class BoardStateSnapshot:
    """
    Contains different attributes representing the state of the board

    "frozen=True", because it is immutable

    Attributes:
      castling_rights: The four castling rights, two per player (left and right sides)
      en_passant_square: The coordinates of the square (if exists) who contain a pawn whose doing a two case move
      halfmove_clock: Counter used solely to apply the 50-move rule
    """

    castling_rights: dict
    en_passant_square: Coords
    halfmove_clock: int