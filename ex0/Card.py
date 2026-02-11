# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Card.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:26:38 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 15:41:26 by qdecross        ###   ########.fr        #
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
    """Base class for all card types in DataDeck.
    Defines common attributes and methods.
    """
    def __init__(self, name: str, cost: int, rarity: str) -> None:
        """init method for Card class.

        Args:
            name (str): Name of the card
            cost (int): Cost of the card
            rarity (str): Rarity of the card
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
        """Play the card and update the game state.

        Args:
            game_state (Dict): Current state of the game

        Returns:
            Dict: Updated state of the game
        """
        pass

    def get_card_info(self) -> Dict:
        """Get information about the card.

        Returns:
            Dict: Information about the card
        """
        return {'name': self.name,
                'cost': self.cost,
                'rarity': self.rarity
                }

    def is_playable(self, available_mana: int) -> bool:
        """Check if the card can be played with the available mana.

        Args:
            available_mana (int): Amount of mana available to play the card

        Returns:
            bool: True if the card can be played, False otherwise
        """
        return available_mana >= self.cost
