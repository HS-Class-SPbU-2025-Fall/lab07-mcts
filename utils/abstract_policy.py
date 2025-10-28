from abc import ABC, abstractmethod
from utils.game import GameState


class AbstractPolicy(ABC):
    """
    Class which represent some agent.
    """
    @abstractmethod
    def get_move(self, state: GameState) -> int:
        """
        Finds the best move for the AI player from the current state.

        Parameters
        ----------
        state : GameState
            The current state of the game.

        Returns
        -------
        int
            The position of the cell where the AI player should make its move. 
            This is represented as an integer corresponding to a cell position in the game grid.
        """
        pass
