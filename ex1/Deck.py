# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Deck.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:26 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 10:09:20 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex0.CreatureCard import CreatureCard
from typing import Dict, List
import random


class Deck():
    """Deck class representing a collection of cards in DataDeck.
    Manages card storage, shuffling, drawing, and deck statistics.
    """
    def __init__(self) -> None:
        self.cards: List[Card] = []

    def add_card(self, card: Card) -> None:
        """Add a card to the deck.

        Args:
            card (Card): The card to be added to the deck
        """
        if isinstance(card, Card):
            self.cards.append(card)
        else:
            raise TypeError("Only instances of Card or its subclasses"
                            " can be added to the deck")

    def remove_card(self, card_name: str) -> bool:
        """Remove a card from the deck by name.

        Args:
            card_name (str): The name of the card to be removed
        Returns:
            bool: True if the card was removed, False if not found
        """
        for card in self.cards:
            if card.name == card_name:
                self.cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        """Shuffle the deck of cards to randomize their order.
        """
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        """Draw a card from the top of the deck.

        Returns:
            Card: The card drawn from the deck
        """
        if not self.cards:
            raise IndexError("Cannot draw from an empty deck")
        return self.cards.pop(0)

    def get_deck_stats(self) -> Dict:
        """Get statistics about the deck, such as card counts and types.

        Returns:
            Dict: A dictionary containing deck statistics
            {
                'total_cards': int,
                'creatures': int,
                'spells': int,
                'artifacts': int,
                'avg_cost': int
            }
        """
        stats: Dict[str, int | float] = {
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
