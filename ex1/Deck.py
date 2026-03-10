# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Deck.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:26 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 08:07:49 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex0.CreatureCard import CreatureCard
from typing import Dict, List, Union
import random


class Deck():
    """Collection managing cards: add, remove, shuffle, draw, stats.

    Args:
        None: represents a player's or pool's deck
    """
    def __init__(self) -> None:
        """Initialize an empty deck.

        Args:
            None: no arguments

        Returns:
            None: deck is initialized with empty card list
        """
        self.cards: List[Card] = []

    def add_card(self, card: Card) -> None:
        """Add a card to the deck after type checking.

        Args:
            card (Card): The card to add to the deck

        Returns:
            None
        """
        if isinstance(card, Card):
            self.cards.append(card)
        else:
            raise TypeError("Only instances of Card or its subclasses"
                            " can be added to the deck")

    def remove_card(self, card_name: str) -> bool:
        """Remove a card from the deck by its name.

        Args:
            card_name (str): The name of the card to remove

        Returns:
            bool: True if removed, False if not found
        """
        for card in self.cards:
            if card.name == card_name:
                self.cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        """Shuffle the deck to randomize card order.

        Args:
            None: no arguments

        Returns:
            None: deck order is randomized in-place
        """
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        """Draw and return the top card of the deck.

        Args:
            None: no arguments

        Returns:
            Card: the drawn card

        Raises:
            IndexError: if the deck is empty
        """
        if not self.cards:
            raise IndexError("Cannot draw from an empty deck")
        return self.cards.pop(0)

    def get_deck_stats(self) -> Dict:
        """Return aggregated statistics about the deck.

        Args:
            None: no arguments

        Returns:
            Dict: counts and average cost for cards in the deck
        """
        stats: Dict[str, Union[int, float]] = {
            'total_cards': len(self.cards),
            'creatures': 0,
            'spells': 0,
            'artifacts': 0,
            'avg_cost': 0,
        }
        for card in self.cards:
            if isinstance(card, SpellCard):
                stats['spells'] += 1
            elif isinstance(card, ArtifactCard):
                stats['artifacts'] += 1
            elif isinstance(card, CreatureCard):
                stats['creatures'] += 1
            stats['avg_cost'] += card.cost

        if stats['total_cards'] > 0:
            stats['avg_cost'] /= stats['total_cards']

        return stats
