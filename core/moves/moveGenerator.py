from core.pieces.piece import Piece
from core.utils.coords import Coords
from core.moves.move import Move
from core.moves.board_state_snapshot import BoardStateSnapshot
from core.moves.move_flags import MoveFlags
from core.board.board import Board
from core.pieces.pieceType import PieceType
from core.utils.color import Color

ORTHOGONAL_DIRECTIONS = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

DIAGONAL_DIRECTIONS = [
    (-1, -1),
    (-1, 1),
    (1, -1),
    (1, 1)
]

L_DIRECTIONS = [
  (-1, -2),
  (-1, 2),
  (1, -2),
  (1, 2),
  (-2, -1),
  (-2, 1),
  (2, -1),
  (2, 1),
]

# Temporary : Pieces name by value of the type
PIECE_TYPE_NAME = {"1" : "PAWN", "2" : "KNIGHT", "3" : "BISHOP", "4" : "ROOK", "5" : "QUEEN", "6" : "KING"}

def generate_pawn_moves(board: Board, piece: Piece, coords: Coords):
    """
    Generates possible moves of a pawn from its coordinates (including putting the king in check)

    Check some rules to apply : En-passant, two cases move, one case move, capture, promotion

    Args:
      board: The board where piece is
      piece: The piece to check
      coords: Coordinates of the piece to check

    Returns:
      A list containing all possible moves of the piece (including putting the king in check)
    """
    moves = []

    direction = -1 if piece.color == Color.WHITE else 1
    start_row = 6 if piece.color == Color.WHITE else 1
    next_row = coords.row + direction

    if 0 <= next_row <= 7:
        if board.squares[next_row][coords.col] is None: # The case is free 

            to_coords = Coords(next_row, coords.col)

            # =========
            # Promotion
            # =========
            if next_row in (0, 7):
                for promo in [PieceType.QUEEN, PieceType.ROOK, PieceType.BISHOP, PieceType.KNIGHT]:
                    moves.append(Move(coords, to_coords, piece, None, board.board_state, MoveFlags(promotion=True), promo))

            # ============
            # No promotion
            # ============          
            else:
                moves.append(Move( coords, to_coords, piece, None, board.board_state, MoveFlags(), None))

    
    # ===============
    # First pawn move
    # ===============
    if coords.row == start_row:
        mid_row = coords.row + direction
        end_row = coords.row + 2 * direction

        if board.squares[mid_row][coords.col] is None and board.squares[end_row][coords.col] is None:
            moves.append(Move(coords, Coords(end_row, coords.col), piece, None, board.board_state, MoveFlags(), None))

    # =======
    # Capture
    # =======
    for dc in [-1, 1]:
        col = coords.col + dc

        if 0 <= col <= 7 and 0 <= next_row <= 7:
            target = board.squares[next_row][col]

            if target is not None and target.color != piece.color:
                to_coords = Coords(next_row, col)

                # =========
                # Promotion
                # =========
                if next_row in (0, 7):
                    for promo in [PieceType.QUEEN, PieceType.ROOK, PieceType.BISHOP, PieceType.KNIGHT]:
                        moves.append(Move(coords, to_coords, piece, target, board.board_state, MoveFlags(promotion=True), promo))

                # ============
                # No promotion
                # ============
                else:
                    moves.append(Move(coords, to_coords, piece, target, board.board_state, MoveFlags(), None))

    eps = board.board_state.en_passant_square


    # ==========
    # En-passant
    # ==========
    if eps and abs(eps.col - coords.col) == 1 and eps.row == coords.row:
        to_coords = Coords(coords.row + direction, eps.col)

        captured = board.squares[eps.row][eps.col]

        moves.append(Move(coords, to_coords, piece, captured, board.board_state, MoveFlags(en_passant=True), None))

    return moves

def generate_sliding_moves(board: Board, piece: Piece, coords: Coords, DIRECTIONS):
  """
  Generate possible moves among their directions (Orthogonal for rook, diagonal for bishop and the two directions for the queen)

  Args:
    board: The board where piece is
    piece: The piece to check
    coords: Coordinates of the piece to check  
    DIRECTIONS: List of possible direction

  Returns:
    A list containing all possible moves of the piece (including putting the king in check)
  """

  moves = []
  for dir in DIRECTIONS:
    i = coords.row
    j = coords.col
    
    while True:
      i = i + dir[0]
      j = j + dir[1]
      to_coords = Coords(i,j)
      if (i < 0 or i > 7 or j < 0 or j > 7):
        break
      if (board.squares[i][j] == None):
        moves.append(Move(coords, to_coords, piece, None, board.board_state, MoveFlags(), None))
      else:
        if (board.squares[i][j].color != piece.color):
          moves.append(Move(coords, to_coords, piece, board.squares[i][j].type, board.board_state, MoveFlags(), None))
        break
  return moves

def generate_king_moves(board: Board, piece: Piece, coords: Coords):
  """
  Generate possible moves of the king (around it for 1 case, and the castles)

  Args:
    board: The board where piece is
    piece: The piece to check
    coords: Coordinates of the piece to check

  Returns:
    A list containing all possible moves of the piece (including putting the king in check)
  """

  moves = []
  for i in range(-1,2):
    for j in range(-1,2):
      if (coords.row + i >= 0 and coords.row + i <= 7 and coords.col + j >= 0 and coords.col + j <= 7):
        to_coords = Coords(coords.row + i, coords.col + j)
        if (board.squares[to_coords.row][to_coords.col] != None):
          if (board.squares[to_coords.row][to_coords.col].color != piece.color):
            moves.append(Move(coords, to_coords, piece, board.squares[i][j].type, board.board_state, MoveFlags(), None))
        else:
          moves.append(Move(coords, to_coords, piece, None, board.board_state, MoveFlags(), None))

  if (board.board_state.castling_rights["white_kingside"] == True and board.squares[0][5] == None and board.squares[0][6] == None):
    moves.append(Move(coords, Coords(0,7), piece, None, board.board_state, MoveFlags(castle=True), None))
    moves.append(Move(Coords(0,7), coords, board.squares[0][7], None, board.board_state, MoveFlags(castle=True), None))

  if (board.board_state.castling_rights["white_queenside"] == True and board.squares[0][1] == None and board.squares[0][2] == None and board.squares[0][3] == None):
    moves.append(Move(coords, Coords(0,0), piece, None, board.board_state, MoveFlags(castle=True), None))
    moves.append(Move(Coords(0,0), coords, board.squares[0][0], None, board.board_state, MoveFlags(castle=True), None))
  
  if (board.board_state.castling_rights["black_kingside"] == True and board.squares[7][5] == None and board.squares[7][6] == None):
    moves.append(Move(coords, Coords(7,7), piece, None, board.board_state, MoveFlags(castle=True), None))
    moves.append(Move(Coords(7,7), coords, board.squares[7][7], None, board.board_state, MoveFlags(castle=True), None))
  
  if (board.board_state.castling_rights["black_queenside"] == True and board.squares[7][1] == None and board.squares[7][2] == None and board.squares[7][3] == None):
    moves.append(Move(coords, Coords(7,0), piece, None, board.board_state, MoveFlags(castle=True), None))
    moves.append(Move(Coords(7,0), coords, board.squares[7][0], None, board.board_state, MoveFlags(castle=True), None))

  return moves

def generate_knight_moves(board: Board, piece: Piece, coords: Coords):
  """
  Generate possible moves of the knight (L direction)

  Args:
    board: The board where piece is
    piece: The piece to check
    coords: Coordinates of the piece to check

  Returns:
    A list containing all possible moves of the piece (including putting the king in check)
  """
  moves = []
  for dir in L_DIRECTIONS:
    i = coords.row + dir[0]
    j = coords.col + dir[1]
    to_coords = Coords(i,j)
    if (i < 0 or i > 7 or j < 0 or j > 7):
      continue
    if (board.squares[i][j] == None):
      moves.append(Move(coords, to_coords, piece, None, board.board_state, MoveFlags(), None))
    else:
      if (board.squares[i][j].color != piece.color):
        moves.append(Move(coords, to_coords, piece, board.squares[i][j].type, board.board_state, MoveFlags(), None))
  return moves

def generate_moves(board: Board):
  """
  Use all generate function for each piece of the board to generate all possible moves of a round.

  Args:
    board: The board of the game, also containing the side to move attribute

  Returns:
    A list containing all possible moves of the board (including putting the king in check)
  """
  moves = []
  for i in range(len(board.squares)):
    for j in range(len(board.squares[i])):
      if (board.squares[i][j] != None and board.squares[i][j].color == board.side_to_move):
        match board.squares[i][j].type:
          case PieceType.ROOK:
            moves += generate_sliding_moves(board, board.squares[i][j], Coords(i, j), ORTHOGONAL_DIRECTIONS)
          case PieceType.PAWN:
            moves += generate_pawn_moves(board, board.squares[i][j], Coords(i, j))
          case PieceType.BISHOP:
            moves += generate_sliding_moves(board, board.squares[i][j], Coords(i, j), DIAGONAL_DIRECTIONS)
          case PieceType.QUEEN:
            moves += generate_sliding_moves(board, board.squares[i][j], Coords(i, j), ORTHOGONAL_DIRECTIONS + DIAGONAL_DIRECTIONS)
          case PieceType.KING:
            moves += generate_king_moves(board, board.squares[i][j], Coords(i, j))
          case PieceType.KNIGHT:
            moves += generate_knight_moves(board, board.squares[i][j], Coords(i, j))
  return moves 


def print_moves(moves):
  """
  Temporary function that display the moves : piece moved, from coordinates, to coodinates, captured piece (if exists)

  Args:
    moves: List of move 
  """
  for move in moves:
    print("Piece : " + PIECE_TYPE_NAME[str(move.piece.type.value)] + " From : " + str(move.from_coords.row) + " " + str(move.from_coords.col) + " | To : " + str(move.to_coords.row) + " " + str(move.to_coords.col) + " | Captured : " + str(move.capturedPiece))