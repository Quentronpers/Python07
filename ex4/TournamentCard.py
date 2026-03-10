# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  TournamentCard.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:30:08 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 08:08:17 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable
from typing import Dict, Any


class TournamentCard(Card, Combatable, Rankable):

    def __init__(self, name, cost, rarity, attack, health):
        """Initialize a TournamentCard with stats and tracking fields.

        Sets up basic card properties (name, cost, rarity) and
        combat/tournament
        related attributes like attack_power, health, max_health,
        wins and losses.

        Args:
            name (str): card name
            cost (int): mana/cost value
            rarity (str): card rarity descriptor
            attack (int): attack power of the card
            health (int): starting health of the card

        Returns:
            None: initializes the TournamentCard instance
        """
        super().__init__(name, cost, rarity)
        self.attack_power = attack
        self.health = health
        self.max_health = health

        self.wins = 0
        self.losses = 0

    def calculate_rating(self) -> int:
        """Compute and return the card's rating based on stats and performance.

        The rating is derived from a base score influenced by attack and
        max health,
        then adjusted by wins and losses to reflect tournament performance.

        Args:
            None: no arguments

        Returns:
            int: computed rating based on stats and performance
        """
        base_score = 1000 + (self.attack_power * 10) + (self.max_health * 10)
        performance_score = (self.wins * 16) - (self.losses * 16)
        return base_score + performance_score

    def update_wins(self, wins: int) -> None:
        """Add the given number of wins to this card's record.

        Args:
            wins (int): number of wins to add

        Returns:
            None: increments the wins counter
        """
        self.wins += wins

    def update_losses(self, losses: int) -> None:
        """Add the given number of losses to this card's record.

        Args:
            losses (int): number of losses to add

        Returns:
            None: increments the losses counter
        """
        self.losses += losses

    def get_rank_info(self) -> Dict:
        """Return the card's ranking information as a dictionary.

        The dictionary contains the current rating, wins and losses.

        Args:
            None: no arguments

        Returns:
            Dict: dictionary with keys 'rating', 'wins', 'losses'
        """
        return {
            "rating": self.calculate_rating(),
            "wins": self.wins,
            "losses": self.losses
        }

    def play(self, game_state: Dict) -> Dict:
        """Produce an action payload that represents playing this card.

        Args:
            game_state (Dict): current game state/context
            (not used in detail here)

        Returns:
            Dict: action payload describing the play of this card
        """
        return {
            "action": "play_tournament_card",
            "card": self.name,
            "info": f"Entering arena with Rating {self.calculate_rating()}"
        }

    def attack(self, target: Any) -> Dict:
        """Return an attack descriptor against the given target.

        The attack descriptor includes attacker name,
        target name and damage value.

        Args:
            target (object): the target being attacked; may have a
            'name' attribute

        Returns:
            Dict: details about the attack including damage and participants
        """
        target_name = target.name if hasattr(target, 'name') else str(target)

        return {
            "attacker": self.name,
            "target": target_name,
            "damage": self.attack_power
        }

    def defend(self, incoming_damage: int) -> Dict:
        """Apply incoming damage to this card and report the result.

        Reduces the card's health by incoming_damage and returns a summary.

        Args:
            incoming_damage (int): damage to apply to this card

        Returns:
            Dict: details about damage taken and remaining health
        """
        self.health -= incoming_damage
        return {
            "defender": self.name,
            "damage_taken": incoming_damage,
            "health_remaining": self.health
        }

    def get_combat_stats(self):
        """Return the current combat stats for this card.

        Args:
            None: no arguments

        Returns:
            dict: current combat stats with 'attack' and 'health'
        """
        return {"attack": self.attack_power, "health": self.health}

    def get_tournament_stats(self) -> Dict:
        """Return tournament-specific stats for the card.

        This is an alias to get_rank_info and exposes rating, wins and losses.

        Args:
            None: no arguments

        Returns:
            Dict: same as get_rank_info(), exposes tournament stats
        """
        return self.get_rank_info()
