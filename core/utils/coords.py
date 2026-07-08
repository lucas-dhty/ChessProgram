class Coords:
  """
  Represents coordinates, with row and col 

  Attributes:
    row: The number of the row
    col: The number of the column
  """
  def __init__(self, row, col):
    self.row = row
    self.col = col

  def from_algebraic(square: str):
    """
    Transform algebraic chess coordinates into coordinates of type Coords

    Args:
      square: the string algebraic coordinates

    Returns:
      Coordinates of type Coords of the algebraic square
    """
    if (len(square) < 2 or len(square) > 2):
      return
    col, row = ord(square[0].lower()) - ord('a'), 8 - int(square[1])

    return Coords(row, col)
  
  def to_algebraic(self):
    """
    Transform coordinates of type Coords into
    algebraic chess coordinate

    Returns:
      Algebraic coordinates
    """
    file = chr(ord('a') + self.col)
    rank = str(8 - self.row)

    return file + rank

  def print_coords(self):
    print("(" + str(self.row) + ", " + str(self.col) + ")")