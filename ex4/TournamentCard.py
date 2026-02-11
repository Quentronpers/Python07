# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  TournamentCard.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:30:08 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 17:53:01 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable
from typing import Dict


class TournamentCard(Card, Combatable, Rankable):

    def __init__(self, name, cost, rarity, attack, health):
        super().__init__(name, cost, rarity)
        self.attack_power = attack
        self.health = health
        self.max_health = health

        self.wins = 0
        self.losses = 0

    def calculate_rating(self) -> int:
        base_score = 1000 + (self.attack_power * 10) + (self.max_health * 10)
        performance_score = (self.wins * 16) - (self.losses * 16)
        return base_score + performance_score

    def update_wins(self, wins: int) -> None:
        self.wins += wins

    def update_losses(self, losses: int) -> None:
        self.losses += losses

    def get_rank_info(self) -> Dict:
        return {
            "rating": self.calculate_rating(),
            "wins": self.wins,
            "losses": self.losses
        }

    def play(self, game_state: Dict) -> Dict:
        return {
            "action": "play_tournament_card",
            "card": self.name,
            "info": f"Entering arena with Rating {self.calculate_rating()}"
        }

    def attack(self, target) -> Dict:
        target_name = target.name if hasattr(target, 'name') else str(target)

        return {
            "attacker": self.name,
            "target": target_name,
            "damage": self.attack_power
        }

    def defend(self, incoming_damage: int) -> Dict:
        self.health -= incoming_damage
        return {
            "defender": self.name,
            "damage_taken": incoming_damage,
            "health_remaining": self.health
        }

    def get_combat_stats(self):
        return {"attack": self.attack_power, "health": self.health}

    def get_tournament_stats(self) -> Dict:
        return self.get_rank_info()
