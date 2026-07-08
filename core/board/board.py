from core.utils.color import Color
from core.pieces.piece import Piece
from core.pieces.pieceType import PieceType
from core.moves.board_state_snapshot import BoardStateSnapshot
from core.utils.coords import Coords

class Board:
  """
  Represents the complete state of a chess game

  Attributes:
    squares: 8x8 board containing the pieces
    side_to_move: Color whose turn it is to play
    board_state: Board information (castling rights, en passant square, half-move clock)
    fullmove_number: Number of round played
    move_history: History of moves played

  """
  def __init__(self):
    self.squares = self._init_squares()
    self.side_to_move = Color.WHITE
    self.board_state = BoardStateSnapshot({"white_kingside": True, "white_queenside": True, "black_kingside": True, "black_queenside": True}, None, 0)
    self.fullmove_number = 1
    self.move_history = []


  @staticmethod
  def _init_squares():
    """
    Returns:
      An 8*8 board containing the initial position of a plate chess
    """
    return [
      [Piece(PieceType.ROOK, Color.WHITE), Piece(PieceType.KNIGHT, Color.WHITE),Piece(PieceType.BISHOP, Color.WHITE),Piece(PieceType.QUEEN, Color.WHITE),Piece(PieceType.KING, Color.WHITE),Piece(PieceType.BISHOP, Color.WHITE),Piece(PieceType.KNIGHT, Color.WHITE),Piece(PieceType.ROOK, Color.WHITE)],
      [Piece(PieceType.PAWN, Color.WHITE) for i in range(8)],
      [None for i in range(8)],
      [None for i in range(8)],
      [None for i in range(8)],
      [None for i in range(8)],
      [Piece(PieceType.PAWN, Color.BLACK) for i in range(8)],
      [Piece(PieceType.ROOK, Color.BLACK), Piece(PieceType.KNIGHT, Color.BLACK),Piece(PieceType.BISHOP, Color.BLACK),Piece(PieceType.QUEEN, Color.BLACK),Piece(PieceType.KING, Color.BLACK),Piece(PieceType.BISHOP, Color.BLACK),Piece(PieceType.KNIGHT, Color.BLACK),Piece(PieceType.ROOK, Color.BLACK)],

    ]

  def is_square_attacked(self, coords: Coords, by_color: Color):
    """
    Check if a square is attack by a piece of the opponent

    Args:
      coords: Coordinates of the piece to check
      by_color: Opponent's color

    Returns:
      True if the square is attack, else False
    """

    # ==================
    # Pawn attacks
    # ==================

    if (coords.col - 1 >= 0 and self.squares[coords.row + by_color.value][coords.col - 1].type == PieceType.PAWN and self.squares[coords.row + by_color.value][coords.col - 1].color == by_color):
      return True
    if (coords.col + 1 >= 0 and self.squares[coords.row + by_color.value][coords.col + 1].type == PieceType.PAWN and self.squares[coords.row + by_color.value][coords.col + 1].color == by_color):
      return True
    return False
  
  def print_board(self):
    """
    Temporary function to print the board

    Traverse the grid of squares and display the corresponding letter according to chess notation
    """
    
    string_grid = ""
    for row in self.squares:
      for element in row:
        if (element != None):
          string_piece = ""
          match element.type:
            case PieceType.PAWN:
              string_piece = "p "
            case PieceType.ROOK:
              string_piece = "r "
            case PieceType.QUEEN:
              string_piece = "q "
            case PieceType.KING:
              string_piece = "k "
            case PieceType.KNIGHT:
              string_piece = "n "
            case PieceType.BISHOP:
              string_piece = "b "
          if (element.color == Color.WHITE):
            string_piece = string_piece.upper()
          string_grid += string_piece
        else:
          string_grid += "- "
      string_grid += "\n"
    print(string_grid)