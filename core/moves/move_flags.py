from dataclasses import dataclass

@dataclass(frozen=True)
class MoveFlags:
    """
    Contains three attributes to represente different flags

    Attributes:
      castle: True if the move is a castle, else False
      promotion: True if the move contain a promotion, else False
      en_passant: True if the move is an en-passant
    """
    
    castle: bool = False
    promotion: bool = False
    en_passant: bool = False