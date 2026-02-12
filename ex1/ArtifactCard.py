# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ArtifactCard.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:18 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:59:45 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from typing import Dict


class ArtifactCard(Card):
    """Artifact card providing persistent effects and durability.

    Args:
        None: subclass of Card representing artifacts
    """
    def __init__(self, name: str, cost: int, rarity: str, durability: int,
                 effect: str) -> None:
        """Initialize an ArtifactCard with durability and effect.

        Args:
            name (str): Name of the artifact card
            cost (int): Mana cost to play the card
            rarity (str): Rarity level of the card
            durability (int): Durability of the artifact
            effect (str): Description of the artifact's effect

        Returns:
            None: instance is initialized
        """
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect

    def play(self, game_state: Dict) -> Dict:
        """Play the artifact and return its effect payload.

        Args:
            game_state (Dict): Current state of the game

        Returns:
            Dict: Effect descriptor and mana used by playing the card
        """
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": self.effect
        }

    def activate_ability(self) -> Dict:
        """Activate the artifact's ability and consume durability.

        Args:
            None: no arguments

        Returns:
            Dict: Result of activation and durability loss
        """
        return {
            "artifact": self.name,
            "effect": self.effect,
            "durability_loss": 1
        }
