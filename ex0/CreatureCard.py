# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  CreatureCard.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:26:44 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:59:44 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from typing import Dict
from ex0.Card import Card


class CreatureCard(Card):
    """Represent a creature card with attack and health stats.

    Args:
        None: this is a card class
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        """Initialize a CreatureCard and validate stats.

        Args:
            name (str): Name of the creature card
            cost (int): Mana cost to play the card
            rarity (str): Rarity level of the card
            attack (int): Attack value of the creature
            health (int): Health value of the creature

        Raises:
            ValueError: If attack or health is less than 1

        Returns:
            None: instance is initialized
        """
        super().__init__(name, cost, rarity)
        if attack < 1 or health < 1:
            raise ValueError("Attack and health must be greater than 0")
        self.attack = attack
        self.health = health

    def play(self, game_state: Dict) -> Dict:
        """Play the creature and report the play result.

        Args:
            game_state (Dict): Current state of the game

        Returns:
            Dict: Updated state or effect caused by playing the card
        """
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Character summoned to battlefield"
        }

    def attack_target(self, target: str) -> Dict:
        """Attack a named target and return the outcome.

        Args:
            target (str): The name of the target to attack

        Returns:
            Dict: Result of the attack action (damage, attacker info)
        """
        target_name = target if isinstance(target, str) else str(target)
        return {
            "attacker": self.name,
            "target": target_name,
            "damage_dealt": self.attack,
            "combat_resolved": True
        }

    def get_card_info(self) -> Dict:
        """Return detailed info about this creature card.

        Args:
            None: no arguments

        Returns:
            Dict: Detailed information including type, attack, health
        """
        info = super().get_card_info()
        info.update({
            "type": "Character",
            "attack": self.attack,
            "health": self.health
        })
        return info
