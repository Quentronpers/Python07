# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  AggressiveStrategy.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:29:02 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 15:57:18 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from typing import List, Dict
from ex0.Card import Card
from ex3.GameStrategy import GameStrategy
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard


class AggressiveStrategy(GameStrategy):

    def execute_turn(self, hand: List[Card], battlefield: List[Card]) -> Dict:
        """Execute an aggressive turn by prioritizing attacking the opponent
        player and then their creatures.
        1. Attack the opponent player with all available creatures.
        2. Plays cards from hand (max mana usage)
        """
        mana_available = 10  # Assuming max mana is 10 for simplicity

        stats = {
            "cards_played": [],
            "mana_used": 0,
            "targets_attacked": [],
            "damage_dealt": 0
        }

        target = "Enemy Player"

        hand.sort(key=lambda c: c.cost)

        for card in list(hand):
            if card.cost <= mana_available:
                mana_available -= card.cost
                stats["mana_used"] += card.cost
                stats["cards_played"].append(card.name)

                if isinstance(card, SpellCard):
                    if getattr(card, "effect_type", "") == "damage":
                        stats["damage_dealt"] += card.cost
                    hand.remove(card)

                elif isinstance(card, CreatureCard):
                    hand.remove(card)
                    battlefield.append(card)

                elif isinstance(card, ArtifactCard):
                    hand.remove(card)
                    battlefield.append(card)

        for card in battlefield:
            if hasattr(card, "attack"):
                if callable(card.attack):
                    res = card.attack(target)
                    if res:
                        stats["damage_dealt"] += res.get("damage", 0)
                        stats["targets_attacked"].append(target)

                elif isinstance(card.attack, int):
                    dmg = card.attack
                    stats["damage_dealt"] += dmg
                    stats["targets_attacked"].append(target)

        return stats

    def get_strategy_name(self) -> str:
        """return the name of the strategy"""
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: List[Card]) -> List[Card]:
        """Sort targets by priority: Player > Creatures
        """
        return sorted(available_targets, key=lambda t:
                      0 if "Player" in str(t) else 1)
