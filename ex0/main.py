# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:26:10 by qdecross        #+#    #+#               #
#  Updated: 2026/02/10 11:54:33 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex0.CreatureCard import CreatureCard


def main():
    print("\n=== DataDeck Card Foundation ===\n")
    print("Testing Abstract Base Class Design:")

    try:
        card_data = {"name": "Custodian Guard",
                     "cost": 7,
                     "rarity": "Rare",
                     "attack": 6,
                     "health": 6
                     }

        custodian = CreatureCard(card_data["name"], card_data["cost"],
                                 card_data["rarity"], card_data["attack"],
                                 card_data["health"])

        print("\nCreatureCard Info:")
        print(custodian.get_card_info())

        available_mana = 8
        print(f"\nPlaying {custodian.name} with "
              f"{available_mana} mana available:")
        print(f"Playable: {custodian.is_playable(available_mana)}")

        if custodian.is_playable(available_mana):
            print(f"Play result: {custodian.play({})}")

        target = "Carnifex"
        print(f"\n{custodian.name} attacks {target}:")
        print(f"Attack result: {custodian.attack_target(target)}")

        low_mana = 3
        print(f"\nTesting insufficient mana ({low_mana} available):")
        print(f"Playable: {custodian.is_playable(low_mana)}")

        print("\nAbstract pattern successfully demonstrated!")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
