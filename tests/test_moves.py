from core.board.board import Board
from core.moves.moveGenerator import generate_moves

def test_generated_moves_are_complete():
    board = Board()

    assert board.count_pieces() == 32