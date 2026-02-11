# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:26:10 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 09:59:55 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


def main() -> None:
    print("\n=== DataDeck Deck Builder ===\n")

    try:
        deck = Deck()
        print("Building deck with different card types...")

        primarch_data = {
            "name": "Roboute Guilliman",
            "cost": 9,
            "rarity": "Legendary",
            "attack": 10,
            "health": 10
        }

        spell_data = {
            "name": "Smite",
            "cost": 2,
            "rarity": "Common",
            "effect_type": "damage"
        }

        artifact_data = {
            "name": "Thunder Hammer",
            "cost": 4,
            "rarity": "Rare",
            "durability": 3,
            "effect": "Permanent: +4 attack to equipped creature"
        }

        primarch = CreatureCard(**primarch_data)
        smite = SpellCard(**spell_data)
        hammer = ArtifactCard(**artifact_data)

        deck.add_card(primarch)
        deck.add_card(smite)
        deck.add_card(hammer)

        stats = deck.get_deck_stats()
        print(f"Deck stats: {stats}")

        print("\nDrawing and playing cards:\n")

        deck.shuffle()

        for _ in range(3):
            card = deck.draw_card()

            card_type = type(card).__name__.replace("Card", "")
            print(f"Drew: {card.name} ({card_type})")

            result = card.play({})
            print(f"Play result: {result}\n")

        print("Polymorphism in action: Same interface, "
              "different card behaviors!")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
