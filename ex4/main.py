# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:26:10 by qdecross        #+#    #+#               #
#  Updated: 2026/02/12 09:38:36 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex4.TournamentPlatform import TournamentPlatform
from ex4.TournamentCard import TournamentCard
import random


def create_random_card(data_pool):
    data = random.choice(data_pool)
    return TournamentCard(
        name=data["name"],
        cost=data["cost"],
        rarity=data["rarity"],
        attack=data["attack"],
        health=data["health"]
    )


def main():

    # Cards available
    w40k_imp_units = [
                # --- IMPERIUM ---
                {"name": "Roboute Guilliman", "cost": 9,
                 "rarity": "Legendary", "attack": 10, "health": 10},
                {"name": "Imperial Guardsman", "cost": 1,
                 "rarity": "Common", "attack": 1, "health": 1},
                {"name": "Space Marine Intercessor", "cost": 4,
                 "rarity": "Rare", "attack": 4, "health": 4},
                {"name": "Terminator Captain", "cost": 6,
                 "rarity": "Rare", "attack": 5, "health": 7},
                {"name": "Sister of Battle", "cost": 3,
                 "rarity": "Common", "attack": 3, "health": 3},
                {"name": "Custodian Guard", "cost": 7,
                 "rarity": "Rare", "attack": 6, "health": 6},
                {"name": "Tech-Priest Dominus", "cost": 5,
                 "rarity": "Rare", "attack": 4, "health": 5},
                {"name": "Skitarii Ranger", "cost": 2,
                 "rarity": "Common", "attack": 2, "health": 2},
                {"name": "Grey Knight Paladin", "cost": 6,
                 "rarity": "Rare", "attack": 5, "health": 5},
                {"name": "Leman Russ Tank", "cost": 7,
                 "rarity": "Rare", "attack": 6, "health": 8},
                {"name": "Dreadnought", "cost": 6,
                 "rarity": "Rare", "attack": 6, "health": 7},
                {"name": "Imperial Knight", "cost": 10,
                 "rarity": "Legendary", "attack": 12, "health": 12},
                {"name": "Commissar", "cost": 3,
                 "rarity": "Rare", "attack": 3, "health": 3},
                {"name": "Saint Celestine", "cost": 8,
                 "rarity": "Legendary", "attack": 7, "health": 7},
                ]
    w40k_xen_units = [
                # --- CHAOS ---
                {"name": "Abaddon the Despoiler", "cost": 9,
                 "rarity": "Legendary", "attack": 10, "health": 9},
                {"name": "Mortarion", "cost": 10,
                 "rarity": "Legendary", "attack": 9, "health": 12},
                {"name": "Magnus the Red", "cost": 10,
                 "rarity": "Legendary", "attack": 12, "health": 8},
                {"name": "Khorne Berzerker", "cost": 4,
                 "rarity": "Rare", "attack": 6, "health": 3},
                {"name": "Plague Marine", "cost": 4,
                 "rarity": "Rare", "attack": 3, "health": 6},
                {"name": "Rubric Marine", "cost": 4,
                 "rarity": "Rare", "attack": 4, "health": 4},
                {"name": "Bloodletter", "cost": 3,
                 "rarity": "Common", "attack": 5, "health": 2},
                {"name": "Daemonette", "cost": 3,
                 "rarity": "Common", "attack": 4, "health": 2},
                {"name": "Chaos Cultist", "cost": 1,
                 "rarity": "Common", "attack": 1, "health": 1},
                {"name": "Heldrake", "cost": 7,
                 "rarity": "Rare", "attack": 7, "health": 7},

                # --- XENOS ---
                {"name": "Ghazghkull Thraka", "cost": 9,
                 "rarity": "Legendary", "attack": 9, "health": 9},
                {"name": "Ork Boy", "cost": 2,
                 "rarity": "Common", "attack": 3, "health": 2},
                {"name": "Gretchin", "cost": 0,
                 "rarity": "Common", "attack": 1, "health": 1},
                {"name": "Nob", "cost": 5,
                 "rarity": "Rare", "attack": 5, "health": 4},

                {"name": "The Swarmlord", "cost": 9,
                 "rarity": "Legendary", "attack": 9, "health": 9},
                {"name": "Genestealer", "cost": 3,
                 "rarity": "Rare", "attack": 5, "health": 3},
                {"name": "Carnifex", "cost": 7,
                 "rarity": "Rare", "attack": 8, "health": 8},
                {"name": "Termagant", "cost": 1,
                 "rarity": "Common", "attack": 2, "health": 1},

                {"name": "Silent King", "cost": 10,
                 "rarity": "Legendary", "attack": 8, "health": 10},
                {"name": "Necron Warrior", "cost": 3,
                 "rarity": "Common", "attack": 3, "health": 3},
                {"name": "Lychguard", "cost": 5,
                 "rarity": "Rare", "attack": 5, "health": 6},
                {"name": "Canoptek Wraith", "cost": 4,
                 "rarity": "Rare", "attack": 4, "health": 4},

                {"name": "Eldar Farseer", "cost": 5,
                 "rarity": "Rare", "attack": 3, "health": 5},
                {"name": "Avatar of Khaine", "cost": 9,
                 "rarity": "Legendary", "attack": 10, "health": 8},
                {"name": "Howling Banshee", "cost": 3,
                 "rarity": "Rare", "attack": 4, "health": 2},
                {"name": "Wraithguard", "cost": 6,
                 "rarity": "Rare", "attack": 5, "health": 7},

                {"name": "Commander Farsight", "cost": 7,
                 "rarity": "Legendary", "attack": 7, "health": 6},
                {"name": "Fire Warrior", "cost": 2,
                 "rarity": "Common", "attack": 2, "health": 2},
                {"name": "Crisis Battlesuit", "cost": 5,
                 "rarity": "Rare", "attack": 4, "health": 5},
                {"name": "Kroot Carnivore", "cost": 2,
                 "rarity": "Common", "attack": 3, "health": 2},
            ]

    # Output of the subject
    print("\n=== DataDeck Tournament Platform (40k Edition) ===\n")

    platform = TournamentPlatform()
    print("Registering Tournament Cards...\n")

    fighters_data1 = random.sample(w40k_imp_units, 1)
    fighters_data2 = random.sample(w40k_xen_units, 1)

    fighters_data = (*fighters_data1, *fighters_data2)

    registered_ids = []
    cards = []

    for data in fighters_data:
        card = TournamentCard(
            name=data["name"],
            cost=data["cost"],
            rarity=data["rarity"],
            attack=data["attack"],
            health=data["health"]
        )

        card_id = platform.register_card(card)
        registered_ids.append(card_id)
        cards.append(card)

        print(f"{card.name} (ID: {card_id}):")
        print("- Interfaces: [Card, Combatable, Rankable]")
        print(f"- Rating: {card.calculate_rating()}")
        print(f"- Record: {card.wins}-{card.losses}\n")

    print("Creating tournament match...")

    p1_id = registered_ids[0]
    p2_id = registered_ids[1]

    match_result = platform.create_match(p1_id, p2_id)

    print(f"Match result: {match_result}")

    print("\nTournament Leaderboard:")
    leaderboard = platform.get_leaderboard()
    for line in leaderboard:
        print(line.replace("\n", " - "))

    print("\nPlatform Report:")
    report = platform.generate_tournament_report()
    print(report)

    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!\n\n")

    print("="*50)

    print("\n\n=== BONUS: WARHAMMER 40K FACTION WAR (5v5) ===")

    imperium_deck = []

    print("\n>>> Imperium Reinforcements:")
    for _ in range(5):
        card = create_random_card(w40k_imp_units)
        c_id = platform.register_card(card)
        imperium_deck.append(c_id)
        print(f"  + {card.name} (ID: {c_id}) "
              f"[Atk:{card.attack_power}/HP:{card.health}]")

    xenos_deck = []

    print("\n>>> Xenos/Chaos Reinforcements:")
    for _ in range(5):
        card = create_random_card(w40k_xen_units)
        c_id = platform.register_card(card)
        xenos_deck.append(c_id)
        print(f"  + {card.name} (ID: {c_id}) "
              f"[Atk:{card.attack_power}/HP:{card.health}]")

    print("\n>>> THE SLAUGHTER BEGINS! <<<")

    fighter_imp = imperium_deck.pop(0)
    fighter_xen = xenos_deck.pop(0)

    round_num = 1

    while True:
        print(f"\nROUND {round_num}: {fighter_imp} VS {fighter_xen} ... ",
              end="")

        result = platform.create_match(fighter_imp, fighter_xen)
        winner_id = result['winner']

        if winner_id == fighter_imp:
            print("Imperium WINS!\n")
            print(f"  -> {fighter_xen} is eliminated.")

            if not xenos_deck:
                print("\n>>> XENOS DECK DEPLETED! <<<")
                break

            fighter_xen = xenos_deck.pop(0)
            print(f"  -> {fighter_xen} enters the arena to face the champion!")

        else:
            print("Xenos WINS!\n")
            print(f"  -> {fighter_imp} is eliminated.")

            if not imperium_deck:
                print("\n>>> IMPERIUM DECK DEPLETED! <<<")
                break

            fighter_imp = imperium_deck.pop(0)
            print(f"  -> {fighter_imp} enters the arena to face the champion!")

        round_num += 1

    print("\n" + "-"*30)
    if not xenos_deck and winner_id == fighter_imp:
        print("VICTORY FOR THE EMPEROR! The Xenos threat is purged.")
    else:
        print("THE GALAXY BURNS! Xenos Domination.")

    print("\n=== Global Hall of Fame (Top 3 performers) ===")
    leaderboard = platform.get_leaderboard()
    for line in leaderboard[:3]:
        print(line.replace("\n", " - "))
    print()


if __name__ == "__main__":
    main()
