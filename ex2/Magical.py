# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Magical.py                                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:28:03 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:58:01 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from abc import ABC, abstractmethod
from typing import Dict, List


class Magical(ABC):
    """Interface for cards that can perform magical actions.

    Args:
        None: this is an interface
    """
    @abstractmethod
    def cast_spell(self, spell_name: str, targets: List) -> Dict:
        """Cast a named spell against the provided targets.

        Args:
            spell_name (str): Name of the spell to cast
            targets (List): Targets affected by the spell

        Returns:
            Dict: Result of the spell cast
        """
        pass

    @abstractmethod
    def channel_mana(self, amount: int) -> Dict:
        """Channel a specified amount of mana.

        Args:
            amount (int): Amount of mana to channel

        Returns:
            Dict: Result of the mana channeling action
        """
        pass

    @abstractmethod
    def get_magic_stats(self) -> Dict:
        """Return the magical statistics of the entity.

        Args:
            None: no arguments

        Returns:
            Dict: Magical statistics (e.g. mana, spells)
        """
        pass
