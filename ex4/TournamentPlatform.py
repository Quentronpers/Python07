# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  TournamentPlatform.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:30:17 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 17:57:27 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex4.TournamentCard import TournamentCard
from typing import Dict, List


class TournamentPlatform():

    def __init__(self):
        self.registry: Dict[str, TournamentCard] = {}
        self.matches_played = 0
        self._counters = {}
    
    def register_card(self, card: TournamentCard) -> str:
        base_name = card.name.split()[0].lower()
        count = self._counters.get(base_name, 0) + 1
        self._counters[base_name] = count
        unique_id = f"{base_name}_{count:03d}"
        self.registry[unique_id] = card
        return unique_id
                
    def create_match(self, card1_id: str, card2_id: str) -> Dict:
    
    def get_leaderboard(self) -> List:
    
    def generate_tournament_report(self) -> Dict:
