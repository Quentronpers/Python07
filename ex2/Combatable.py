# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Combatable.py                                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:55 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 08:08:00 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from abc import ABC, abstractmethod
from typing import Dict, Any


class Combatable(ABC):
    """Interface for cards able to engage in combat.

    Args:
        None: this is an interface
    """
    @abstractmethod
    def attack(self, target: Any) -> Dict:
        """Attack a given target and return the result.

        Args:
            target: The target being attacked

        Returns:
            Dict: Result of the attack action
        """
        pass

    @abstractmethod
    def defend(self, incoming_damage: int) -> Dict:
        """Handle incoming damage and return defense result.

        Args:
            incoming_damage (int): The amount of damage incoming

        Returns:
            Dict: Result of the defense action
        """
        pass

    @abstractmethod
    def get_combat_stats(self) -> Dict:
        """Retrieve combat statistics for the entity.

        Args:
            None: no arguments

        Returns:
            Dict: Combat statistics (e.g. attack, health)
        """
        pass
