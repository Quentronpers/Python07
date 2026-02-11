# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ArtifactCard.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:18 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 10:00:43 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from typing import Dict


class ArtifactCard(Card):
    """ArtifactCard class representing artifact cards in DataDeck.
    Inherits from the base Card class and implements specific behavior
    for artifact cards.
    """
    def __init__(self, name: str, cost: int, rarity: str, durability: int,
                 effect: str) -> None:
        """Initialize an ArtifactCard instance.

        Args:
            name (str): Name of the artifact card
            cost (int): Mana cost to play the card
            rarity (str): Rarity level of the card
            durability (int): Durability value of the artifact
            effect (str): Description of the artifact's effect
        """
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect

    def play(self, game_state: Dict) -> Dict:
        """Play the artifact card and update the game state.

        Args:
            game_state (Dict): Current state of the game

        Returns:
            Dict: Updated state of the game after playing the card
        """
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": self.effect
        }

    def activate_ability(self) -> Dict:
        """Activate the artifact's ability and update the game state.

        Returns:
            Dict: Updated state of the game after activating the ability
        """
        return {
            "artifact": self.name,
            "effect": self.effect,
            "durability_loss": 1
        }
