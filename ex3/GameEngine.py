# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  GameEngine.py                                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:29:22 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 08:12:55 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy
from typing import Dict, List, Optional, Any
from ex0.Card import Card


class GameEngine:

    def __init__(self) -> None:
        self.factory: Optional[CardFactory] = None
        self.strategy: Optional[GameStrategy] = None
        self.hand: List[Card] = []
        self.battlefield: List[Card] = []
        self.turn_count = 0
        self.total_damage_dealt = 0
        self.total_cards_generated = 0

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        """Configure engine with a factory and a strategy.

        Args:
            factory (CardFactory): generator for cards and decks
            strategy (GameStrategy): controller for turn logic

        Returns:
            None: configures engine and resets internal state
        """
        self.factory = factory
        self.strategy = strategy
        self.hand = []
        self.battlefield = []
        self.turn_count = 0
        self.total_damage_dealt = 0
        self.total_cards_generated = 0

    def simulate_turn(self) -> Dict[str, Any]:
        """Simulate one turn using the configured strategy.

        Args:
            None: uses engine's configured factory and strategy

        Returns:
            Dict: result summary for the turn (damage, cards played)
        """
        if not self.factory or not self.strategy:
            raise RuntimeError("Engine not configured.\
                               Call configure_engine first.")

        if not self.hand and not self.battlefield:
            deck_data = self.factory.create_themed_deck(10)
            for card_list in deck_data.values():
                self.hand.extend(card_list)

            self.total_cards_generated += len(self.hand)

        hand_display = [f"{card.name} ({card.cost})" for card in self.hand]
        print(f"Hand: [{', '.join(hand_display)}]")

        turn_result = self.strategy.execute_turn(self.hand, self.battlefield)

        self.turn_count += 1
        self.total_damage_dealt += turn_result.get("damage_dealt", 0)

        return turn_result

    def get_engine_status(self) -> Dict[str, Any]:
        """Return the current engine status.

        Args:
            None: no arguments

        Returns:
            Dict: status including turns, strategy, damage, cards created
        """
        return {
            "turns_simulated": self.turn_count,
            "strategy_used":
            self.strategy.get_strategy_name() if self.strategy else None,
            "total_damage": self.total_damage_dealt,
            "cards_created": self.total_cards_generated,
            }
