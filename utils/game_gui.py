"""Tic-Tac-Toe GUI Implementation"""
from functools import partial
import time

from ipywidgets import widgets, HBox, VBox, Layout
from IPython.display import display

from utils.game import GameState
from utils.game_constants import GameFieldConstants, GameStateConstants
from utils.game import play_move, check_result, game_is_over
from utils.abstract_policy import AbstractPolicy

class GUIGame:
    """
    This class implements a tic-tac-toe game with a graphical user interface (GUI).
    It has a bot as the second player, allowing a human player to interact 
    with the game through the GUI.
    """

    def __init__(self, ai_player: AbstractPolicy):
        """
        Creates a virtual game instance with an AI-controlled second player.

        Parameters
        ----------
        ai_player : AbstractPolicy
            An object that implements the behavior of the AI player. 
            This object should define how the AI player makes decisions 
            and responds to the game state.
        """
        self._ai_player = ai_player
        self._button_list = []
        self._tic_tac_toe_field = VBox()
        self._text_box = widgets.Text(
            value="Move: X", layout=Layout(width="129px", height="40px")
        )
        self._size = GameFieldConstants.FIELD_SIZE
        self._state: GameState = None

        for i in range(self._size**2):
            button = widgets.Button(
                description="",
                disabled=False,
                button_style="",
                tooltip="",
                icon="",
                layout=Layout(width="40px", height="40px"),
            )
            button.on_click(partial(self._on_button_clicked, i))
            self._button_list.append(button)

        self._tic_tac_toe_field = VBox(
            [
                HBox(self._button_list[i * self._size : (i + 1) * self._size])
                for i in range(self._size)
            ]
        )
        display(VBox([self._text_box, self._tic_tac_toe_field]))

    def start_game(self, computer_starts=True):
        """
        Launches the game.

        Parameters
        ----------
        computer_starts : bool
            Indicates whether the AI player makes the first move. 
            If set to True, the AI player starts the game; if False, the human player starts.
        """

        self._state = GameState()
        if computer_starts:
            self._state = play_move(self._state, self._ai_player.get_move(self._state))
            self._update_field()

    def _update_field(self):
        self._text_box.value = "Move: " + (
            "X" if self._state.next_player == GameFieldConstants.X_CELL else "O"
        )
        for i in range(self._size):
            for j in range(self._size):
                if self._state.cells[i * self._size + j] == GameFieldConstants.O_CELL:
                    self._button_list[i * self._size + j].description = "o"
                if self._state.cells[i * self._size + j] == GameFieldConstants.X_CELL:
                    self._button_list[i * self._size + j].description = "x"

    def _update_status(self):
        result = check_result(self._state)
        if result == GameStateConstants.X_WINS:
            self._text_box.value = "X wins"
        elif result == GameStateConstants.O_WINS:
            self._text_box.value = "O wins"
        else:
            self._text_box.value = "Draw"

    def _on_button_clicked(self, index, button):
        if game_is_over(self._state):
            self._update_status()
            return

        i = int(index // self._size)
        j = index % self._size

        if self._state.cells[i * self._size + j] != GameFieldConstants.EMPTY_CELL:
            self._text_box.value = "Incorrect move!"
            return

        self._state = play_move(self._state, index)
        self._update_field()
        time.sleep(0.1)
        if game_is_over(self._state):
            self._update_status()
            return

        ai_move = self._ai_player.get_move(self._state)
        self._state = play_move(self._state, ai_move)
        self._update_field()

        if game_is_over(self._state):
            self._update_status()
            return
