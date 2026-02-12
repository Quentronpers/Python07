# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  GameStrategy.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:28:45 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:55:29 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from abc import ABC, abstractmethod
from typing import List, Dict


class GameStrategy(ABC):

    @abstractmethod
    def execute_turn(self, hand: List, battlefield: List) -> Dict:
        """Execute one turn according to this strategy.

        Args:
            hand (List): current hand of cards available to play
            battlefield (List): cards currently on the battlefield

        Returns:
            Dict: summary of actions performed during the turn
        """
        pass

    @abstractmethod
    def get_strategy_name(self) -> str:
        """Return the human-readable name of the strategy.

        Args:
            None: no arguments

        Returns:
            str: strategy name
        """
        pass

    @abstractmethod
    def prioritize_targets(self, available_targets: List) -> List:
        """Order available targets by this strategy's priority.

        Args:
            available_targets (List): potential targets to prioritize

        Returns:
            List: targets sorted by strategy priority
        """
        pass
