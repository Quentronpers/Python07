# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  SpellCard.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:06 by qdecross        #+#    #+#               #
#  Updated: 2026/02/10 12:00:50 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from typing import List, Dict
from enum import Enum


class EffectType(Enum):
    DAMAGE = "damage"
    HEAL = "heal"
    BUFF = "buff"
    DEBUF = "debufF"


class SpellCard(Card):
    """SpellCard class representing spell cards in DataDeck.
    Inherits from the base Card class and implements specific
    behavior for spell cards.
    """
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        """Initialize a SpellCard instance.

        Args:
            name (str): Name of the spell card
            cost (int): Mana cost to play the card
            rarity (str): Rarity level of the card
            effect_type (str): Type of effect the spell has
                                (e.g., "Damage", "Heal", "Buff")
        """
        super().__init__(name, cost, rarity)
        valid_effecttype = [r.value for r in EffectType]
        if rarity not in valid_effecttype:
            raise ValueError(f"Invalid rarity '{rarity}'. "
                             f"Must be one of {valid_effecttype}")
        self.effect_type = effect_type

    def play(self, game_state: Dict) -> Dict:
        """Play the spell card and update the game state.

        Args:
            game_state (Dict): Current state of the game

        Returns:
            Dict: Updated state of the game after playing the card
        """

    def resolve_effect(self, targets: List) -> Dict:
        """Resolve the spell's effect on the given targets and
        update the game state.

        Args:
            targets (List): List of targets affected by the spell

        Returns:
            Dict: Updated state of the game after resolving the effect
        """
