# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:26:10 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 08:39:49 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical
from ex2.EliteCard import EliteCard
import random


def main():
    print("\n=== DataDeck Ability System===\n")

    primarch_spells = {
        "Smite": 2,
        "Orbital Bombardment": 7
    }

    primarch = EliteCard(
        name="Roboute Guilliman",
        cost=9,
        rarity="Legendary",
        attack=10,
        health=10,
        mana=5,
        spells=primarch_spells
    )

    print("EliteCard capabilities:")

    card = [Card.play.__name__,
            Card.get_card_info.__name__,
            Card.is_playable.__name__]

    print(f"Card: {card}")

    combatable = [Combatable.attack.__name__,
                  Combatable.defend.__name__,
                  Combatable.get_combat_stats.__name__]

    print(f"Combatable: {combatable}")

    magical = [Magical.cast_spell.__name__,
               Magical.channel_mana.__name__,
               Magical.get_magic_stats.__name__]

    print(f"Magical: {magical}")

    print(f"\nPlaying {primarch.name} (Elite Card):\n")

    print("Combat phase:")
    attack_result = primarch.attack("Enemy")
    print(f"Attack result: {attack_result}")

    defense_result = primarch.defend(random.randint(1, 10))
    print(f"Defense result: {defense_result}")

    print("\nMagic phase:")

    spell_result = primarch.cast_spell("Smite", ["Enemy"])
    print(f"Spell cast: {spell_result}")

    channel_result = primarch.channel_mana(random.randint(1, 5))
    print(f"Mana channel: {channel_result}")

    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    main()
