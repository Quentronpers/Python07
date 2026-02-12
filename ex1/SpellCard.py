# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  SpellCard.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:06 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:59:45 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from typing import List, Dict
from enum import Enum


class EffectType(Enum):
    DAMAGE = "damage"
    HEAL = "heal"
    BUFF = "buff"
    DEBUF = "debuff"


class SpellCard(Card):
    """Spell card with a defined effect type (damage/heal/buff/debuff).

    Args:
        None: subclass of Card representing spells
    """
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        """Initialize a SpellCard and validate its effect type.

        Args:
            name (str): Name of the spell card
            cost (int): Mana cost to play the card
            rarity (str): Rarity level of the card
            effect_type (str): Type of the effect (e.g. "damage")

        Raises:
            ValueError: If effect_type is invalid

        Returns:
            None: instance is initialized
        """
        super().__init__(name, cost, rarity)
        valid_effecttype = [r.value for r in EffectType]
        if effect_type not in valid_effecttype:
            raise ValueError(f"Invalid effect type '{effect_type}'. "
                             f"Must be one of {valid_effecttype}")
        self.effect_type = effect_type

    def play(self, game_state: Dict) -> Dict:
        """Play the spell and return its declared effect.

        Args:
            game_state (Dict): Current state of the game

        Returns:
            Dict: Effect descriptor and mana used for the spell
        """
        return_str = ""
        if self.effect_type == "damage":
            return_str = f"Deal {self.cost} damage to target"
        elif self.effect_type == "heal":
            return_str = f"Heal {self.cost} health points to target"
        else:
            return_str = f"Apply {self.effect_type} effect to target"

        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": return_str
        }

    def resolve_effect(self, targets: List) -> Dict:
        """Resolve the spell's effect on supplied targets.

        Args:
            targets (List): List of targets affected by the spell

        Returns:
            Dict: Result including spell name, targets and effect type
        """
        target_names = [str(target) for target in targets]
        return {
            "spell": self.name,
            "targets": target_names,
            "effect_type": self.effect_type
        }
