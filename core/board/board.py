from core.utils.color import Color
from core.pieces.piece import Piece
from core.pieces.pieceType import PieceType
from core.moves.board_state_snapshot import BoardStateSnapshot
from core.utils.coords import Coords
from core.moves.move import Move
from copy import deepcopy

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

  def get_piece(self, coords: Coords):
    return self.squares[coords.row][coords.col]
  
  def set_piece(self, coords: Coords, piece: Piece):
    self.squares[coords.row][coords.col] = piece

  def count_pieces(self):
    """
    Count the number of pieces on the board

    Returns:
      The number of pieces on the board
    """
    counter = 0
    for row in self.squares:
      for piece in row:
        if (piece != None):
          counter += 1
    return counter

  @staticmethod
  def _init_squares():
    """
    Returns:
      An 8*8 board containing the initial position of a plate chess
    """
    return [
      [Piece(PieceType.ROOK, Color.BLACK), Piece(PieceType.KNIGHT, Color.BLACK),Piece(PieceType.BISHOP, Color.BLACK),Piece(PieceType.QUEEN, Color.BLACK),Piece(PieceType.KING, Color.BLACK),Piece(PieceType.BISHOP, Color.BLACK),Piece(PieceType.KNIGHT, Color.BLACK),Piece(PieceType.ROOK, Color.BLACK)],
      [Piece(PieceType.PAWN, Color.BLACK) for i in range(8)],
      [None for i in range(8)],
      [None for i in range(8)],
      [None for i in range(8)],
      [None for i in range(8)],
      [Piece(PieceType.PAWN, Color.WHITE) for i in range(8)],
      [Piece(PieceType.ROOK, Color.WHITE), Piece(PieceType.KNIGHT, Color.WHITE),Piece(PieceType.BISHOP, Color.WHITE),Piece(PieceType.QUEEN, Color.WHITE),Piece(PieceType.KING, Color.WHITE),Piece(PieceType.BISHOP, Color.WHITE),Piece(PieceType.KNIGHT, Color.WHITE),Piece(PieceType.ROOK, Color.WHITE)],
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
  
  def from_fen(fen: str):
    """
    Transforn a Forsyth–Edwards Notation into a board of type Board.

    Args:
      fen: The strint containing the Forsyth–Edwards Notation and so, all necessary information to create a complete board

    Returns:
      A board with all the necessary information to play
    """
    board = Board()

    placement, turn, castling, en_passant, halfmove, fullmove = fen.split()
    squares = [[None for i in range(8)] for j in range(8)]
    split_row = placement.split("/")

    for index,row in enumerate(split_row):
      col = 0
      for char in row:
        if (char.isdigit()):
          col += int(char)
        
        elif (char.isalpha()):
          color = Color.WHITE if (char.isupper()) else Color.BLACK
          char = char.lower()
          match char:
            case "r":
              squares[index][col] = Piece(PieceType.ROOK, color)
            case "n":
              squares[index][col] = Piece(PieceType.KNIGHT, color)
            case "b":
              squares[index][col] = Piece(PieceType.BISHOP, color)
            case "q":
              squares[index][col] = Piece(PieceType.QUEEN, color)
            case "k":
              squares[index][col] = Piece(PieceType.KING, color)
            case "p":
              squares[index][col] = Piece(PieceType.PAWN, color)
          
          col +=1

    board.squares = squares
    board.side_to_move = Color.WHITE if (turn == "w") else Color.BLACK
    
    castling_rights = {"white_kingside": "K" in castling, "white_queenside": "Q" in castling, "black_kingside": "k" in castling, "black_queenside": "q" in castling}
    board.board_state = BoardStateSnapshot(castling_rights, Coords.from_algebraic(en_passant), int(halfmove))     
    board.fullmove_number = int(fullmove)

    return board
  
  def board_to_fen(self):
    fen = ""

    for row_index, row in enumerate(self.squares):
        empty_count = 0

        for piece in row:
            if piece is None:
                empty_count += 1
            else:
                if empty_count > 0:
                    fen += str(empty_count)
                    empty_count = 0

                fen += piece.piece_to_char()

        if empty_count > 0:
            fen += str(empty_count)

        if row_index != 7:
            fen += "/"

    fen += " b " if self.side_to_move == Color.BLACK else " w "

    if (self.board_state.castling_rights["white_kingside"]): fen += "K"
    if (self.board_state.castling_rights["white_queenside"]): fen += "Q"
    if (self.board_state.castling_rights["black_kingside"]): fen += "k"
    if (self.board_state.castling_rights["black_queenside"]): fen += "q "

    if (self.board_state.en_passant_square): fen += self.board_state.en_passant_square.to_algebraic()
    else: fen += "- "

    fen += str(self.board_state.halfmove_clock) + " " + str(self.fullmove_number)
    return fen
  
  def update_castling_rights(self, move: Move):
    """
    Update the castling rights after a move

    Args:
      move: the move to apply
    """
    castling_rights = self.board_state.castling_rights
    if (move.piece != None and move.piece.type == PieceType.KING):
      self.board_state = BoardStateSnapshot({"white_kingside": False, "white_queenside": False, "black_kingside": False, "black_queenside": False}, self.board_state.en_passant_square, self.board_state.halfmove_clock)
    elif (move.piece != None and move.piece.type == PieceType.ROOK and move.from_coords == Coords(0,0)):
      castling_rights["black_queenside"] = False
    elif (move.piece != None and move.piece.type == PieceType.ROOK and move.from_coords == Coords(0,7)):
      castling_rights["black_kingside"] = False
    elif (move.piece != None and move.piece.type == PieceType.ROOK and move.from_coords == Coords(7,0)):
      castling_rights["white_queenside"] = False
    elif (move.piece != None and move.piece.type == PieceType.ROOK and move.from_coords == Coords(7,7)):
      castling_rights["white_kingside"] = False
    self.board_state = BoardStateSnapshot(castling_rights, self.board_state.en_passant_square, self.board_state.halfmove_clock)
    
  def update_en_passant(self, move: Move):
    """
    Update the en passant square in the board_state attribute

    Args:
      move: the move to apply
    """
    if (move.piece != None and move.piece.type == PieceType.PAWN and abs(int(move.to_coords.row) - int(move.from_coords.row) == 2)):
      self.board_state = BoardStateSnapshot(self.board_state.castling_rights, move.to_coords, self.board_state.halfmove_clock)
    else:
      self.board_state = BoardStateSnapshot(self.board_state.castling_rights, None, self.board_state.halfmove_clock)


  def update_halfmove_clock(self, move: Move):
    """
    Update the halfmove clock in the board_state attribute

    Args:
      move: the move to apply
    """
    halfmove_clock = self.board_state.halfmove_clock
    if (move.piece != None and (move.piece.type == PieceType.PAWN or move.capturedPiece != None)):
      halfmove_clock = 0
    else:
      halfmove_clock += 1
    self.board_state = BoardStateSnapshot(self.board_state.castling_rights, self.board_state.en_passant_square, halfmove_clock)

  def switch_turn(self):
    """
    Switch the side_to_move attribute
    """
    self.side_to_move = Color.WHITE if self.side_to_move == Color.BLACK else Color.BLACK
  
  def apply_move(self, move: Move):
    """
    Apply a move by moving the piece and updating castling rights, en passant, halfmove clock and side to move

    Args:
      move: move to apply
    """
    piece = self.get_piece(move.from_coords)
    self.set_piece(move.from_coords, None)
    self.set_piece(move.to_coords, piece)

    self.update_castling_rights(move)
    self.update_en_passant(move)
    self.update_halfmove_clock(move)

    if (self.side_to_move == Color.BLACK):
      self.fullmove_number += 1

    self.switch_turn()

  def undo_move(self, move: Move):
    """
    Undo a move by using the move applied 

    Args:
      move: move applied, to undo
    """
    self.set_piece(move.from_coords, move.piece)
    self.set_piece(move.to_coords, move.capturedPiece)
    self.board_state = move.boardStateBefore
    if (self.side_to_move == Color.WHITE): 
      self.fullmove_number -= 1

    self.switch_turn()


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

  def print_stats(self):
    """
    Display all stats of a board : board, side to move, castling rights, en passant square, halfmove clock and fullmove clock 
    """
    self.print_board()

    print("Au tour des : " + "Blanc" if self.side_to_move == Color.WHITE else "Noir")

    print("Droits aux roques : ")
    print("\t Petit roque blanc : " + " Oui" if self.board_state.castling_rights["white_kingside"] else "")
    print("\t Grand roque blanc : " + " Oui" if self.board_state.castling_rights["white_queenside"] else "")
    print("\t Petit roque noir : " + " Oui" if self.board_state.castling_rights["black_kingside"] else "")
    print("\t Petit roque noir : " + " Oui" if self.board_state.castling_rights["black_queenside"] else "")

    print("En passant : " + "Non" if self.board_state.en_passant_square == None else self.board_state.en_passant_square.print_coords())

    print("Halfmove clock : " + str(self.board_state.halfmove_clock))

    print("Fullmove clock : " + str(self.fullmove_number))

  def copy(self):
    return deepcopy(self)