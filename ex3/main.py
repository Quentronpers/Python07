# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  main.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:26:10 by qdecross        #+#    #+#               #
#  Updated: 2026/02/11 17:20:06 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex3.GameEngine import GameEngine
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy


def main():
    print("\n=== DataDeck Game Simulation ===\n")

    engine = GameEngine()
    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()

    engine.configure_engine(factory, strategy)

    print("Configuring Fantasy Card Game...")
    print(f"Factory: {factory.get_factory_name()}")
    print(f"Strategy: {strategy.get_strategy_name()}")
    supported = factory.get_supported_types()
    print("Available types :")
    for category, cards in supported.items():
        preview = ", ".join(cards[:6]) + "..."
        print(f"  {category.capitalize()}: {preview}")
    print()

    print("Simulating aggressive turn...")
    try:
        turn_report = engine.simulate_turn()

        print("\nTurn execution:")

        print(f"Strategy: {strategy.get_strategy_name()}")
        print(f"Actions: {turn_report}\n")

        print("Game report:")
        print(f"{engine.get_engine_status()}")

    except Exception as e:
        print(f"An error occurred during simulation: {e}")

    print("\nAbstract Factory + Strategy Pattern:"
          " Maximum flexibility achieved!")


if __name__ == "__main__":
    main()
