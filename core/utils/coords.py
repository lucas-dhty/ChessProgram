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

    Returns:
      Coordinates of type Coords of the algebraic square
    """
    if (len(square) < 2 or len(square) > 2):
      return
    row, col = ord(square[0].lower()) - ord('a'), 8 - int(square[1])

    return Coords(row, col)
  
  def print_coords(self):
    print("(" + str(self.row) + ", " + str(self.col) + ")")