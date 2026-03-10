# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  TournamentPlatform.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:30:17 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 08:13:51 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex4.TournamentCard import TournamentCard
from typing import Dict, List, Any


class TournamentPlatform():

    def __init__(self) -> None:
        """Initialize the tournament platform storage and counters.

        Sets up an internal registry for cards, a match counter and
        helper counters for generating unique IDs.

        Args:
            None: no arguments

        Returns:
            None: initializes platform state
        """
        self.registry: Dict[str, TournamentCard] = {}
        self.matches_played = 0
        self._counters: Dict[str, int] = {}

    def register_card(self, card: TournamentCard) -> str:
        """Register a TournamentCard and return a unique identifier.

        Generates a slug-based unique id from the card name and stores the
        card in the internal registry.

        Args:
            card (TournamentCard): card instance to register

        Returns:
            str: unique identifier assigned to the registered card
        """
        base_name = card.name.replace(" ", "_").lower()
        count = self._counters.get(base_name, 0) + 1
        self._counters[base_name] = count
        unique_id = f"{base_name}_{count:03d}"
        self.registry[unique_id] = card
        return unique_id

    def create_match(self, card1_id: str, card2_id: str) -> Dict[str, Any]:
        """Simulate a single exchange between two registered
        cards and record result.

        Fetches both cards, resolves a single attack/defend exchange for each,
        determines a winner by remaining health, updates wins/losses and
        increments the platform match counter.

        Args:
            card1_id (str): identifier of the first registered card
            card2_id (str): identifier of the second registered card

        Returns:
            Dict: match result including winner id, loser id and their ratings
        """
        if card1_id not in self.registry or card2_id not in self.registry:
            raise ValueError("One or both cards are not registered.")

        c1 = self.registry[card1_id]
        c2 = self.registry[card2_id]

        dmg_to_2 = c1.attack(c2)["damage"]
        c2.defend(dmg_to_2)

        dmg_to_1 = c2.attack(c1)["damage"]
        c1.defend(dmg_to_1)

        winner = None
        loser = None

        if c1.health > c2.health:
            winner, loser = c1, c2
            winner_id, loser_id = card1_id, card2_id
        elif c2.health > c1.health:
            winner, loser = c2, c1
            winner_id, loser_id = card2_id, card1_id
        else:
            winner, loser = c1, c2
            winner_id, loser_id = card1_id, card2_id

        winner.update_wins(1)
        loser.update_losses(1)

        self.matches_played += 1

        return {
            "winner": winner_id,
            "loser": loser_id,
            "winner_rating": winner.calculate_rating(),
            "loser_rating": loser.calculate_rating()
        }

    def get_leaderboard(self) -> List[str]:
        """Return a list of formatted leaderboard lines sorted by rating.

        Produces human-readable lines showing position, card name and rating
        together with win-loss record.

        Args:
            None: no arguments

        Returns:
            List: formatted leaderboard lines sorted by rating descending
        """
        cards = list(self.registry.values())

        cards.sort(key=lambda c: c.calculate_rating(), reverse=True)

        leaderboard = []
        for i, card in enumerate(cards, 1):
            stats = card.get_rank_info()
            line = (f"{i}. {card.name}\n"
                    f"   Rating: {stats['rating']} "
                    f"({stats['wins']}-{stats['losses']})")
            leaderboard.append(line)

        return leaderboard

    def generate_tournament_report(self) -> Dict[str, Any]:
        """Generate aggregated statistics about the platform
        and registered cards.

        Computes total registered cards, matches played, average rating and
        returns a small status summary.

        Args:
            None: no arguments

        Returns:
            Dict: summary statistics about the platform and cards
        """
        total_cards = len(self.registry)

        if total_cards > 0:
            avg = sum(c.calculate_rating() for c
                      in self.registry.values()) / total_cards
        else:
            avg = 0

        return {
            "total_cards": total_cards,
            "matches_played": self.matches_played,
            "avg_rating": int(avg),
            "platform_status": "active"
        }
