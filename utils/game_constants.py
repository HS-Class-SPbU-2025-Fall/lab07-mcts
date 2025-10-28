"""Game related constants"""
from enum import IntEnum

class GameFieldConstants(IntEnum):
    """Game field constants"""
    FIELD_SIZE = 5
    IN_LINE_TO_WIN = 4

    EMPTY_CELL = 0
    X_CELL = 1
    O_CELL = 2


class GameStateConstants(IntEnum):
    """Game status constants"""
    NOT_OVER = 0
    X_WINS = 1
    O_WINS = 2
    DRAW = 3
