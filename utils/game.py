"""Tic-Tac-Toe Domain Representation"""
import copy

import numpy as np
import numpy.typing as npt

from utils.game_constants import GameFieldConstants, GameStateConstants


class GameState:
    """
    Implements the state of a tic-tac-toe game.

    Attributes
    ----------
    cells : np.ndarray
        An array that contains information about the current game state.
    next_player : int
        The value to be written to a cell on the next game move.
    """

    def __init__(self):
        """Creates a new empty game field."""
        self.cells = np.full(
            (GameFieldConstants.FIELD_SIZE * GameFieldConstants.FIELD_SIZE), 
            GameFieldConstants.EMPTY_CELL
        )
        self.next_player = GameFieldConstants.X_CELL

    def __hash__(self) -> int:
        return hash(str(self.cells))

    def __eq__(self, other: "GameState") -> bool:
        return (self.cells == other.cells).all()


def check_line_result(line: npt.NDArray) -> GameStateConstants:
    """
    Checks whether a line contains a sequence of 'n' identical values in a row.

    Parameters
    ----------
    line : np.ndarray
        The line to be checked.

    Returns
    -------
    GameStateConstants
        A value that characterizes the current state of the line:
        - NOT_OVER
        - X_WINS
        - O_WINS
        - DRAW
    """
    x_count = 0
    o_count = 0
    not_over = False
    for cell in line:
        if cell == GameFieldConstants.X_CELL:
            x_count += 1
            o_count = 0
            if x_count == GameFieldConstants.IN_LINE_TO_WIN:
                return GameStateConstants.X_WINS
        elif cell == GameFieldConstants.O_CELL:
            o_count += 1
            x_count = 0
            if o_count == GameFieldConstants.IN_LINE_TO_WIN:
                return GameStateConstants.O_WINS
        else:
            x_count = 0
            o_count = 0
            not_over = True
    if not_over:
        return GameStateConstants.NOT_OVER
    return GameStateConstants.DRAW


def check_result(game_state: GameState) -> GameStateConstants:
    """
    Checks the state of the game for the existence of winning combinations.

    Parameters
    ----------
    game_state : GameState
        The state of the game to be checked.

    Returns
    -------
    GameStateConstants
        A value that characterizes the current state of the game:
        - NOT_OVER
        - X_WINS
        - O_WINS
        - DRAW
    """
    not_over = False
    cells_matrix = game_state.cells.reshape(
        GameFieldConstants.FIELD_SIZE, GameFieldConstants.FIELD_SIZE
    )

    lines_to_check = []
    for row in range(GameFieldConstants.FIELD_SIZE):
        lines_to_check.append(cells_matrix[row, :])
    for column in range(GameFieldConstants.FIELD_SIZE):
        lines_to_check.append(cells_matrix[:, column])

    for diag_num in range(GameFieldConstants.FIELD_SIZE):
        diagonal1 = np.diag(cells_matrix, diag_num)
        diagonal2 = np.diag(np.fliplr(cells_matrix), diag_num)
        diagonal3 = np.diag(cells_matrix, -diag_num)
        diagonal4 = np.diag(np.fliplr(cells_matrix), -diag_num)
        if len(diagonal1) < GameFieldConstants.IN_LINE_TO_WIN:
            break
        lines_to_check.append(diagonal1)
        lines_to_check.append(diagonal2)
        lines_to_check.append(diagonal3)
        lines_to_check.append(diagonal4)

    for line in lines_to_check:
        result = check_line_result(line)
        if result == GameStateConstants.NOT_OVER:
            not_over = True
        elif result != GameStateConstants.DRAW:
            return result

    if not_over:
        return GameStateConstants.NOT_OVER

    return GameStateConstants.DRAW


def get_possible_moves(game_state: GameState) -> npt.NDArray:
    """
    Returns a list of the possible moves.

    Parameters
    ----------
    game_state : GameState
        The state of the game to check.

    Returns
    -------
    np.ndarray
        An array of the possible moves, represented as positions of empty cells in the cell array
        (in other words, these positions can be numbers from 0 to 8).
    """
    return np.where(game_state.cells == GameFieldConstants.EMPTY_CELL)[0]


def game_is_over(game_state: GameState) -> bool:
    """
    Checks whether the game is over (either a draw or a winning state has occurred).

    Parameters
    ----------
    game_state : GameState
        The state of the game to check.

    Returns
    -------
    bool
        True if the game is over, False otherwise.
    """
    return check_result(game_state) != GameStateConstants.NOT_OVER


def play_move(game_state: GameState, move: int) -> GameState | None:
    """
    Executes the move of the next player to the cell at the specified 'move' position.
    Note that information about the player (`X` or `O`) who is next to move 
    is included within the game state.

    Parameters
    ----------
    game_state : GameState
        The current state of the game.
    move : int
        The position of the cell for the move.

    Returns
    -------
    GameState | None
        The new game state after the move, or None if the move is incorrect.
    """
    if game_state.cells[move] == GameFieldConstants.EMPTY_CELL:
        next_state = copy.deepcopy(game_state)
        next_state.cells[move] = game_state.next_player
        next_state.next_player = (
            GameFieldConstants.O_CELL if game_state.next_player == GameFieldConstants.X_CELL
            else GameFieldConstants.X_CELL
        )
        return next_state
    return None
