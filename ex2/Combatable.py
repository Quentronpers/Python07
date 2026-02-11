# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Combatable.py                                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:55 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 10:17:33 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from abc import ABC, abstractmethod
from typing import Dict


class Combatable(ABC):
    """Combatable interface for cards that can engage in combat.
    Defines methods for attacking and retrieving combat statistics.
    """
    @abstractmethod
    def attack(self, target) -> Dict:
        """Attack a target and return the result of the attack.
        Args:
            target: The target being attacked
        Returns:
            Dict: A dictionary containing the result of the attack
        """
        pass

    @abstractmethod
    def defend(self, incoming_damage: int) -> Dict:
        """Defend against an incoming attack and return the result.
        Args:
            incoming_damage (int): The amount of damage incoming
        Returns:
            Dict: A dictionary containing the result of the defense
        """
        pass

    @abstractmethod
    def get_combat_stats(self) -> Dict:
        """Retrieve the combat statistics of the entity.
        Returns:
            Dict: A dictionary containing the combat statistics
        """
        pass
