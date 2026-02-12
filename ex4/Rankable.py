# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Rankable.py                                       :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:29:56 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:50:39 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from abc import ABC, abstractmethod
from typing import Dict


class Rankable(ABC):

    @abstractmethod
    def calculate_rating(self) -> int:
        """Return the numeric rating used to compare Rankable objects.

        This method computes and returns an integer score representing the
        overall rank of the object.

        Args:
            None: no arguments

        Returns:
            int: calculated rating value for ranking
        """
        pass

    @abstractmethod
    def update_wins(self, wins: int) -> None:
        """Increase the stored wins count by the given amount.

        Args:
            wins (int): number of wins to add to the object's record

        Returns:
            None: updates internal wins count in-place
        """
        pass

    @abstractmethod
    def update_losses(self, losses: int) -> None:
        """Increase the stored losses count by the given amount.

        Args:
            losses (int): number of losses to add to the object's record

        Returns:
            None: updates internal losses count in-place
        """
        pass

    @abstractmethod
    def get_rank_info(self) -> Dict:
        """Return a mapping describing the object's ranking information.

        The returned dictionary should include at least the rating and the
        current wins and losses (for example {'rating': int, 'wins': int,
        'losses': int}).

        Args:
            None: no arguments

        Returns:
            Dict: ranking information dictionary
        """
        pass
