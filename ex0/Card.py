# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Card.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:26:38 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:59:45 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from abc import ABC, abstractmethod
from typing import Dict
from enum import Enum


class Rarity(Enum):
    COMMON = "Common"
    Rare = "Rare"
    EPIC = "Epic"
    LEGENDARY = "Legendary"


class Card(ABC):
    """Base class for all cards; holds common attributes.

    Args:
        None: this is an abstract base class
    """
    def __init__(self, name: str, cost: int, rarity: str) -> None:
        """Initialize card with name, cost and rarity.

        Args:
            name (str): Name of the card
            cost (int): Cost of the card
            rarity (str): Rarity of the card

        Returns:
            None: instance is initialized
        """
        self.name = name
        self.cost = cost
        valid_rarities = [r.value for r in Rarity]
        if rarity not in valid_rarities:
            raise ValueError(f"Invalid rarity '{rarity}'. "
                             f"Must be one of {valid_rarities}")
        self.rarity = rarity

    @abstractmethod
    def play(self, game_state: Dict) -> Dict:
        """Play the card and apply its effect to game_state.

        Args:
            game_state (Dict): Current state of the game

        Returns:
            Dict: Updated state or effect produced by playing the card
        """
        pass

    def get_card_info(self) -> Dict:
        """Return basic information about the card.

        Args:
            None: no arguments

        Returns:
            Dict: Mapping with 'name', 'cost' and 'rarity'
        """
        return {'name': self.name,
                'cost': self.cost,
                'rarity': self.rarity
                }

    def is_playable(self, available_mana: int) -> bool:
        """Check if the card can be played with given mana.

        Args:
            available_mana (int): Amount of mana available to play card

        Returns:
            bool: True if playable, False otherwise
        """
        return available_mana >= self.cost
