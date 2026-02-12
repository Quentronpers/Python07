# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  CardFactory.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:28:53 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:55:29 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from abc import ABC, abstractmethod
from typing import Dict
from ex0.Card import Card


class CardFactory(ABC):

    @abstractmethod
    def create_creature(self, name_or_power: str | int | None = None) \
            -> Card:
        """Create a creature card.

        Args:
            name_or_power (str|int|None): optional name or power hint

        Returns:
            Card: created CreatureCard instance
        """
        pass

    @abstractmethod
    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        """Create a spell card.

        Args:
            name_or_power (str|int|None): optional name or cost hint

        Returns:
            Card: created SpellCard instance
        """
        pass

    @abstractmethod
    def create_artifact(self, name_or_power: str | int | None = None) \
            -> Card:
        """Create an artifact card.

        Args:
            name_or_power (str|int|None): optional name or cost hint

        Returns:
            Card: created ArtifactCard instance
        """
        pass

    @abstractmethod
    def create_themed_deck(self, size: int) -> Dict:
        """Create a themed deck of cards.

        Args:
            size (int): number of cards to generate

        Returns:
            Dict: grouped cards by type
        """
        pass

    @abstractmethod
    def get_supported_types(self) -> Dict:
        """Return the supported card types and entries.

        Args:
            None: no arguments

        Returns:
            Dict: supported types mapping to lists of names
        """
        pass
