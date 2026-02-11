# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Magical.py                                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:28:03 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 10:20:14 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from abc import ABC, abstractmethod
from typing import Dict, List


class Magical(ABC):
    """Magical interface for cards that can perform magical actions.
    Defines methods for casting spells and channeling mana.
    """
    @abstractmethod
    def cast_spell(self, spell_name: str, targets: List) -> Dict:
        """Generate the effect of casting a spell on given targets.
        Args:
            spell_name (str): The name of the spell being cast
            targets (List): A list of targets affected by the spell
        Returns:
            Dict: A dictionary containing the result of the spell cast
        """
        pass

    @abstractmethod
    def channel_mana(self, amount: int) -> Dict:
        """Channel a certain amount of mana and return the result.
        Args:
            amount (int): The amount of mana to channel
        Returns:
            Dict: A dictionary containing the result of the mana channeling
        """
        pass

    @abstractmethod
    def get_magic_stats(self) -> Dict:
        """Retrieve the magical statistics of the entity.
        Returns:
            Dict: A dictionary containing the magical statistics
        """
        pass
