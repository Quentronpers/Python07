# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  EliteCard.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:28:15 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 08:08:11 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from ex2.Magical import Magical
from ex2.Combatable import Combatable
from typing import Dict, List, Optional, Any
import random


class EliteCard (Card, Combatable, Magical):
    """Elite card combining combat and magic capabilities.

    Args:
        None: class represents an elite card type
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int, mana: int,
                 spells: Optional[Dict[str, int]] = None) -> None:
        """Initialize an EliteCard with combat and magic stats.

        Args:
            name (str): Name of the elite card
            cost (int): Mana cost to play the card
            rarity (str): Rarity level of the card
            attack (int): Attack value of the elite card
            health (int): Health value of the elite card
            mana (int): Starting mana pool for the card
            spells (Optional[Dict[str,int]]): Known spells and costs

        Returns:
            None: instance is initialized
        """
        super().__init__(name, cost, rarity)

        self.attack_power = attack
        self.health = health
        self.max_health = health

        self.mana = mana
        self.max_mana = mana

        self.known_spells = spells if spells else {"Fireball": 4, "Heal": 2}

    def play(self, game_state: Dict) -> Dict:
        """Play this elite card and return the play result.

        Args:
            game_state (Dict): Current state of the game

        Returns:
            Dict: State update or effect caused by playing the card
        """
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": f"{self.name} enters the battlefield ! tremble mortals !"
        }

    def attack(self, target: Any) -> Dict:
        """Perform a melee attack against a target.

        Args:
            target: The target to attack (card or player)

        Returns:
            Dict: Attack result including damage and attacker info
        """
        target_name = target if isinstance(target, str) else str(target)
        return {
            "attacker": self.name,
            "target": target_name,
            "damage": self.attack_power,
            "combat_type": "melee",
        }

    def defend(self, incoming_damage: int) -> Dict:
        """Defend against incoming damage and update health.

        Args:
            incoming_damage (int): Incoming damage amount

        Returns:
            Dict: Defense outcome with damage blocked and taken
        """
        block_roll = random.randint(0, 5)

        damage_blocked = min(block_roll, incoming_damage)
        damage_taken = incoming_damage - damage_blocked

        self.health -= damage_taken

        return {
            "defender": self.name,
            "damage_taken": damage_taken,
            "damage_blocked": damage_blocked,
            "still_alive": self.health > 0
        }

    def get_combat_stats(self) -> Dict:
        """Return combat statistics for this elite card.

        Args:
            None: no arguments

        Returns:
            Dict: Combat stats such as attack and current health
        """
        return {
            "attack": self.attack_power,
            "health": self.health,
        }

    def cast_spell(self, spell_name: str, targets: List) -> Dict:
        """Cast a named spell if sufficient mana is available.

        Args:
            spell_name (str): Spell name to cast
            targets (List): Targets for the spell

        Returns:
            Dict: Result of the cast including mana used
        """
        spell_cost = self.known_spells.get(spell_name, 999)

        if self.mana >= spell_cost:
            self.mana -= spell_cost
        else:
            spell_cost = 0

        return {
                "caster": self.name,
                "spell": spell_name,
                "targets": targets,
                "mana_used": spell_cost
                }

    def channel_mana(self, amount: int) -> Dict:
        """Restore mana to this elite card's pool.

        Args:
            amount (int): Amount of mana to restore

        Returns:
            Dict: Result of mana channeling and new total mana
        """
        self.mana += amount
        return {
            "channeled": amount,
            "total_mana": self.mana
        }

    def get_magic_stats(self) -> Dict:
        """Return magical statistics for this elite card.

        Args:
            None: no arguments

        Returns:
            Dict: Magical stats such as current and max mana
        """
        return {
            "mana": self.mana,
            "max_mana": self.max_mana
        }
