# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  EliteCard.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:28:15 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 11:13:49 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from ex2.Magical import Magical
from ex2.Combatable import Combatable
from typing import Dict, List, Optional
import random


class EliteCard (Card, Combatable, Magical):
    """EliteCard class representing elite cards in DataDeck.
    Inherits from the base Card class and implements both Combatable and
    Magical interfaces to provide enhanced capabilities.
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int, mana: int,
                 spells: Optional[Dict[str, int]] = None) -> None:
        """Initialize an EliteCard instance.
        Args:
            name (str): Name of the elite card
            cost (int): Mana cost to play the card
            rarity (str): Rarity level of the card
            attack (int): Attack value of the elite card
            health (int): Health value of the elite card
            mana (str): Type of mana required to play the card
            defense (int): Defense value of the elite card
            spells (Optional[Dict[str, int]]): Dictionary of spells known by
            the elite card with their mana costs
        """
        super().__init__(name, cost, rarity)

        self.attack_power = attack
        self.health = health
        self.max_health = health

        self.mana = mana
        self.max_mana = mana

        self.known_spells = spells if spells else {"Fireball": 4, "Heal": 2}

    def play(self, game_state: Dict) -> Dict:
        """Play the elite card and update the game state.
          Args:
              game_state (Dict): Current state of the game
          Returns:
              Dict: Updated state of the game after playing the card
        """
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": f"{self.name} enters the battlefield ! tremble mortals !"
        }

    def attack(self, target) -> Dict:
        """Attack a target with this elite card.
        Args:
            target: The target to attack (could be another card or player)
        Returns:
            Dict: Result of the attack action
        """
        target_name = target if isinstance(target, str) else str(target)
        return {
            "attacker": self.name,
            "target": target_name,
            "damage": self.attack_power,
            "combat_type": "melee",
        }

    def defend(self, incoming_damage: int) -> Dict:
        """Defend against an incoming attack and update health accordingly.
        Args:
            incoming_damage (int): The amount of damage incoming
        Returns:
            Dict: Result of the defense action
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
        """Get the current combat statistics of the elite card.
        Returns:
            Dict: Current combat statistics including attack, health
            and defense
        """
        return {
            "attack": self.attack_power,
            "health": self.health,
        }

    def cast_spell(self, spell_name: str, targets: List) -> Dict:
        """Cast a spell with the elite card.
        Args:
            spell_name (str): Name of the spell to cast
            targets (List): List of targets for the spell
        Returns:
            Dict: Result of the spell casting action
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
        """Channel mana to restore the elite card's mana pool.
        Args:
            amount (int): The amount of mana to channel
        Returns:
            Dict: Result of the mana channeling action
        """
        self.mana += amount
        return {
            "channeled": amount,
            "total_mana": self.mana
        }

    def get_magic_stats(self) -> Dict:
        """Get the current magical statistics of the elite card.
        Returns:
            Dict: Current magical statistics including mana and known spells
        """
        return {
            "mana": self.mana,
            "max_mana": self.max_mana
        }
