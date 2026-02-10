# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  Deck.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:27:26 by qdecross        #+#    #+#               #
#  Updated: 2026/02/10 11:33:40 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from typing import Dict


class Deck():
    """Deck class representing a collection of cards in DataDeck.
    Manages card storage, shuffling, drawing, and deck statistics.
    """
    def add_card(self, card: Card) -> None:
        """Add a card to the deck.

        Args:
            card (Card): The card to be added to the deck
        """

    def remove_card(self, card_name: str) -> bool:
        """Remove a card from the deck by name.

        Args:
            card_name (str): The name of the card to be     removed
        Returns:
            bool: True if the card was removed, False if not found
        """

    def shuffle(self) -> None:
        """Shuffle the deck of cards to randomize their order.
        """

    def draw_card(self) -> Card:
        """Draw a card from the top of the deck.

        Returns:
            Card: The card drawn from the deck
        """

    def get_deck_stats(self) -> Dict:
        """Get statistics about the deck, such as card counts and types.

        Returns:
            Dict: A dictionary containing deck statistics
            {
                'total_cards': int,
                'creature_cards': int,
                'spell_cards': int,
                'artifact_cards': int,
                'rarity_distribution': Dict[str, int]
            }
        """
