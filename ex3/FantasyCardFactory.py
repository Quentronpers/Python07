# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  FantasyCardFactory.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 15:29:12 by qdecross        #+#    #+#               #
#  Updated: 2026/03/10 08:11:23 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex3.CardFactory import CardFactory
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex0.Card import Card
from typing import Dict, List
import random


class FantasyCardFactory(CardFactory):

    def __init__(self):
        """Initialize the factory with pools of card data.

        Args:
            None: no arguments

        Returns:
            None: prepares internal data for creatures, spells, artifacts
        """

        self._creature_data_base = [
            # --- IMPERIUM ---
            {"name": "Roboute Guilliman", "cost": 9, "rarity": "Legendary",
             "attack": 10, "health": 10},
            {"name": "Imperial Guardsman", "cost": 1, "rarity": "Common",
             "attack": 1, "health": 1},
            {"name": "Space Marine Intercessor", "cost": 4,
             "rarity": "Rare", "attack": 4, "health": 4},
            {"name": "Terminator Captain", "cost": 6, "rarity": "Rare",
             "attack": 5, "health": 7},
            {"name": "Sister of Battle", "cost": 3, "rarity": "Common",
             "attack": 3, "health": 3},
            {"name": "Custodian Guard", "cost": 7, "rarity": "Rare",
             "attack": 6, "health": 6},
            {"name": "Tech-Priest Dominus", "cost": 5, "rarity": "Rare",
             "attack": 4, "health": 5},
            {"name": "Skitarii Ranger", "cost": 2, "rarity": "Common",
             "attack": 2, "health": 2},
            {"name": "Grey Knight Paladin", "cost": 6, "rarity": "Rare",
             "attack": 5, "health": 5},
            {"name": "Leman Russ Tank", "cost": 7, "rarity": "Rare",
             "attack": 6, "health": 8},
            {"name": "Dreadnought", "cost": 6, "rarity": "Rare",
             "attack": 6, "health": 7},
            {"name": "Imperial Knight", "cost": 10, "rarity": "Legendary",
             "attack": 12, "health": 12},
            {"name": "Commissar", "cost": 3, "rarity": "Rare",
             "attack": 3, "health": 3},
            {"name": "Saint Celestine", "cost": 8, "rarity": "Legendary",
             "attack": 7, "health": 7},
            # --- CHAOS ---
            {"name": "Abaddon the Despoiler", "cost": 9, "rarity": "Legendary",
             "attack": 10, "health": 9},
            {"name": "Mortarion", "cost": 10, "rarity": "Legendary",
             "attack": 9, "health": 12},
            {"name": "Magnus the Red", "cost": 10, "rarity": "Legendary",
             "attack": 12, "health": 8},
            {"name": "Khorne Berzerker", "cost": 4, "rarity": "Rare",
             "attack": 6, "health": 3},
            {"name": "Plague Marine", "cost": 4, "rarity": "Rare",
             "attack": 3, "health": 6},
            {"name": "Rubric Marine", "cost": 4, "rarity": "Rare",
             "attack": 4, "health": 4},
            {"name": "Bloodletter", "cost": 3, "rarity": "Common",
             "attack": 5, "health": 2},
            {"name": "Daemonette", "cost": 3, "rarity": "Common",
             "attack": 4, "health": 2},
            {"name": "Chaos Cultist", "cost": 1, "rarity": "Common",
             "attack": 1, "health": 1},
            {"name": "Heldrake", "cost": 7, "rarity": "Rare",
             "attack": 7, "health": 7},
            # --- XENOS ---
            {"name": "Ghazghkull Thraka", "cost": 9, "rarity": "Legendary",
             "attack": 9, "health": 9},
            {"name": "Ork Boy", "cost": 2, "rarity": "Common",
             "attack": 3, "health": 2},
            {"name": "Gretchin", "cost": 0, "rarity": "Common",
             "attack": 1, "health": 1},
            {"name": "Nob", "cost": 5, "rarity": "Rare",
             "attack": 5, "health": 4},
            {"name": "The Swarmlord", "cost": 9, "rarity": "Legendary",
             "attack": 9, "health": 9},
            {"name": "Genestealer", "cost": 3, "rarity": "Rare",
             "attack": 5, "health": 3},
            {"name": "Carnifex", "cost": 7, "rarity": "Rare",
             "attack": 8, "health": 8},
            {"name": "Termagant", "cost": 1, "rarity": "Common",
             "attack": 2, "health": 1},
            {"name": "Silent King", "cost": 10, "rarity": "Legendary",
             "attack": 8, "health": 10},
            {"name": "Necron Warrior", "cost": 3, "rarity": "Common",
             "attack": 3, "health": 3},
            {"name": "Lychguard", "cost": 5, "rarity": "Rare",
             "attack": 5, "health": 6},
            {"name": "Canoptek Wraith", "cost": 4, "rarity": "Rare",
             "attack": 4, "health": 4},
            {"name": "Eldar Farseer", "cost": 5, "rarity": "Rare",
             "attack": 3, "health": 5},
            {"name": "Avatar of Khaine", "cost": 9, "rarity": "Legendary",
             "attack": 10, "health": 8},
            {"name": "Howling Banshee", "cost": 3, "rarity": "Rare",
             "attack": 4, "health": 2},
            {"name": "Wraithguard", "cost": 6, "rarity": "Rare",
             "attack": 5, "health": 7},
            {"name": "Commander Farsight", "cost": 7, "rarity": "Legendary",
             "attack": 7, "health": 6},
            {"name": "Fire Warrior", "cost": 2, "rarity": "Common",
             "attack": 2, "health": 2},
            {"name": "Crisis Battlesuit", "cost": 5, "rarity": "Rare",
             "attack": 4, "health": 5},
            {"name": "Kroot Carnivore", "cost": 2, "rarity": "Common",
             "attack": 3, "health": 2},
        ]
        self._spell_data_base = [
            # --- OFFENSIVE ---
            {"name": "Smite", "cost": 2, "rarity": "Common",
             "effect_type": "damage"},
            {"name": "Orbital Bombardment", "cost": 7, "rarity": "Legendary",
             "effect_type": "damage"},
            {"name": "Exterminatus", "cost": 10, "rarity": "Legendary",
             "effect_type": "damage"},
            {"name": "Frag Grenade", "cost": 1, "rarity": "Common",
             "effect_type": "damage"},
            {"name": "Psychic Scream", "cost": 4, "rarity": "Rare",
             "effect_type": "damage"},
            {"name": "Doombolt", "cost": 5, "rarity": "Rare",
             "effect_type": "damage"},
            {"name": "Executioner", "cost": 6, "rarity": "Rare",
             "effect_type": "damage"},
            {"name": "Infernal Gaze", "cost": 3, "rarity": "Rare",
             "effect_type": "damage"},
            {"name": "Melta Bomb", "cost": 4, "rarity": "Rare",
             "effect_type": "damage"},
            {"name": "Plasma Blast", "cost": 3, "rarity": "Rare",
             "effect_type": "damage"},

            # --- BUFFS ---
            {"name": "For the Emperor!", "cost": 1, "rarity": "Common",
             "effect_type": "buff"},
            {"name": "Waaagh!", "cost": 6, "rarity": "Legendary",
             "effect_type": "buff"},
            {"name": "Warptime", "cost": 4, "rarity": "Rare",
             "effect_type": "buff"},
            {"name": "Guide", "cost": 2, "rarity": "Common",
             "effect_type": "buff"},
            {"name": "Hammerhand", "cost": 3, "rarity": "Rare",
             "effect_type": "buff"},
            {"name": "Canticles of the Omnissiah", "cost": 2,
             "rarity": "Rare", "effect_type": "buff"},
            {"name": "Synaptic Link", "cost": 3, "rarity": "Rare",
             "effect_type": "buff"},
            {"name": "Da Jump", "cost": 4, "rarity": "Rare",
             "effect_type": "buff"},
            {"name": "Litany of Hate", "cost": 2, "rarity": "Common",
             "effect_type": "buff"},
            {"name": "Combat Stimms", "cost": 1, "rarity": "Common",
             "effect_type": "buff"},

            # --- HEALING / REPAIR ---
            {"name": "Narthecium Heal", "cost": 3, "rarity": "Rare",
             "effect_type": "heal"},
            {"name": "Repair Protocol", "cost": 2, "rarity": "Rare",
             "effect_type": "heal"},
            {"name": "The Flesh is Weak", "cost": 4, "rarity": "Rare",
             "effect_type": "heal"},
            {"name": "Reanimation Protocols", "cost": 5, "rarity": "Legendary",
             "effect_type": "heal"},
            {"name": "Catalyst", "cost": 3, "rarity": "Rare",
             "effect_type": "heal"},
            {"name": "Grandfather's Blessing", "cost": 4, "rarity": "Rare",
             "effect_type": "heal"},
            {"name": "Field Medic", "cost": 2, "rarity": "Common",
             "effect_type": "heal"},

            # --- DEBUFFS / CONTROL ---
            {"name": "Null Zone", "cost": 5, "rarity": "Rare",
             "effect_type": "debuff"},
            {"name": "Doom", "cost": 4, "rarity": "Rare",
             "effect_type": "debuff"},
            {"name": "Jinx", "cost": 3, "rarity": "Rare",
             "effect_type": "debuff"},
            {"name": "The Horror", "cost": 2, "rarity": "Common",
             "effect_type": "debuff"},
            {"name": "Mind War", "cost": 4, "rarity": "Rare",
             "effect_type": "debuff"},
            {"name": "Paroxysm", "cost": 3, "rarity": "Rare",
             "effect_type": "debuff"},
            {"name": "Tanglefoot Grenade", "cost": 2, "rarity": "Rare",
             "effect_type": "debuff"},
            {"name": "Suppressing Fire", "cost": 1, "rarity": "Common",
             "effect_type": "debuff"},
            {"name": "Psychic Scourge", "cost": 3, "rarity": "Rare",
             "effect_type": "damage"},
            {"name": "Vortex of Doom", "cost": 8, "rarity": "Legendary",
             "effect_type": "damage"},
        ]
        self._artifact_data_base = [
            # --- LEGENDARY RELICS ---
            {"name": "Golden Throne", "cost": 10, "rarity": "Legendary",
             "durability": 10,
             "effect": "Permanent: You cannot lose the game"},
            {"name": "The Black Blade", "cost": 8, "rarity": "Legendary",
             "durability": 5,
             "effect": "Permanent: Destroy any minion damaged by this"},
            {"name": "The Burning Blade", "cost": 7, "rarity": "Legendary",
             "durability": 4, "effect": "Permanent: +5 attack, ignores armor"},
            {"name": "Armor of Russ", "cost": 6, "rarity": "Legendary",
             "durability": 6,
             "effect": "Permanent: Gives equipping creature Invulnerable"},
            {"name": "Gauntlets of Ultramar", "cost": 6, "rarity": "Legendary",
             "durability": 5, "effect": "Permanent: Double attacks"},
            {"name": "Staff of Tomorrow", "cost": 7, "rarity": "Legendary",
             "durability": 4,
             "effect": "Permanent: Look at the top 3 cards of your deck"},
            {"name": "Talisman of Arthas Moloch", "cost": 6,
             "rarity": "Legendary",
             "durability": 3, "effect": "Permanent: Immune to Spells"},
            # --- Rare WARGEAR ---
            {"name": "Thunder Hammer", "cost": 4, "rarity": "Rare",
             "durability": 3,
             "effect": "Permanent: +4 attack to equipped creature"},
            {"name": "Rosarius", "cost": 5, "rarity": "Rare",
             "durability": 1,
             "effect": "Permanent: Give a creature Divine Shield"},
            {"name": "Iron Halo", "cost": 4, "rarity": "Rare",
             "durability": 2,
             "effect": "Permanent: +2 Health and Divine Shield"},
            {"name": "Jump Pack", "cost": 3, "rarity": "Rare",
             "durability": 3, "effect": "Permanent: Creature gains Flying"},
            {"name": "Refractor Field", "cost": 4, "rarity": "Rare",
             "durability": 3,
             "effect": "Permanent: 50% chance to ignore damage"},
            {"name": "Force Stave", "cost": 4, "rarity": "Rare",
             "durability": 4,
             "effect": "Permanent: +2 Attack, +2 Spell Damage"},
            {"name": "Phase Shifter", "cost": 5, "rarity": "Rare",
             "durability": 3, "effect": "Permanent: Creature ignores Taunt"},
            {"name": "Banshee Mask", "cost": 3, "rarity": "Rare",
             "durability": 2,
             "effect": "Permanent: Enemies cannot trigger traps"},
            {"name": "Ghosthelm", "cost": 4, "rarity": "Rare",
             "durability": 4,
             "effect": "Permanent: Prevent the first spell damage each turn"},
            # --- Rare GEAR ---
            {"name": "Storm Shield", "cost": 3, "rarity": "Rare",
             "durability": 5,
             "effect": "Permanent: +3 health to equipped creature"},
            {"name": "Teleport Homer", "cost": 1, "rarity": "Rare",
             "durability": 1,
             "effect": "Permanent: Summon a Terminator next turn"},
            {"name": "Power Sword", "cost": 3, "rarity": "Rare",
             "durability": 3, "effect": "Permanent: +3 Attack"},
            {"name": "Chainsword", "cost": 2, "rarity": "Rare",
             "durability": 4, "effect": "Permanent: +2 Attack"},
            {"name": "Cameleoline Cloak", "cost": 2, "rarity": "Rare",
             "durability": 3, "effect": "Permanent: Creature has Stealth"},
            {"name": "Servo-Arm", "cost": 3, "rarity": "Rare",
             "durability": 3,
             "effect": "Permanent: Repair 2 health to Mech at end of turn"},
            {"name": "Kustom Force Field", "cost": 3, "rarity": "Rare",
             "durability": 2,
             "effect": "Permanent: Adjacent units take -1 damage"},
            {"name": "Synapse Node", "cost": 3, "rarity": "Rare",
             "durability": 4, "effect": "Permanent: Units do not flee"},
            {"name": "Markerlight", "cost": 2, "rarity": "Rare",
             "durability": 3,
             "effect": "Permanent: +1 Accuracy to ranged attacks"},
            # --- COMMON GEAR ---
            {"name": "Auspex Scan", "cost": 2, "rarity": "Common",
             "durability": 2,
             "effect": "Permanent: Reveal enemy stealth units"},
            {"name": "Bolter", "cost": 2, "rarity": "Common",
             "durability": 4, "effect": "Permanent: +2 attack"},
            {"name": "Lasgun", "cost": 1, "rarity": "Common",
             "durability": 5, "effect": "Permanent: +1 attack"},
            {"name": "Combat Knife", "cost": 0, "rarity": "Common",
             "durability": 2, "effect": "Permanent: +1 attack"},
            {"name": "Flak Armor", "cost": 1, "rarity": "Common",
             "durability": 3, "effect": "Permanent: +1 health"},
            {"name": "Choppa", "cost": 1, "rarity": "Common",
             "durability": 3, "effect": "Permanent: +2 attack"},
            {"name": "Purity Seal", "cost": 1, "rarity": "Common",
             "durability": 1,
             "effect": "Permanent: Remove one negative effect"},
            {"name": "Ammo Crate", "cost": 1, "rarity": "Common",
             "durability": 1, "effect": "Permanent: Reload weapon"},
            {"name": "abaddon's Talon", "cost": 8, "rarity": "Legendary",
             "durability": 4, "effect": "Permanent: +5 Attack and Lifesteal"},
            {"name": "Daemon's Eye", "cost": 4, "rarity": "Rare",
             "durability": 3, "effect": "Permanent: Reveal enemy hand"},
            {"name": "Plague Censer", "cost": 3, "rarity": "Rare",
             "durability": 2,
             "effect": "Permanent: Deal 1 damage to all enemies end of turn"},
            {"name": "Skull of Corruption", "cost": 4, "rarity": "Rare",
             "durability": 3,
             "effect": "Permanent: Enemy spells cost (1) more"},
            {"name": "Mark of Chaos", "cost": 2, "rarity": "Common",
             "durability": 3, "effect": "Permanent: +1/+1 to Demons"},
            {"name": "Chaos Icon", "cost": 3, "rarity": "Rare",
             "durability": 3,
             "effect": "Permanent: Summon a Cultist end of turn"},
            {"name": "Warpstone Shard", "cost": 2, "rarity": "Common",
             "durability": 2, "effect": "Permanent: +1 Spell Damage"},
            {"name": "Hellforged Sword", "cost": 5, "rarity": "Rare",
             "durability": 4, "effect": "Permanent: +3 Attack"},
        ]

    def create_creature(self, name_or_power: str | int | None = None) \
            -> Card:
        """Create a CreatureCard by name, by attack value, or random.

        Args:
            name_or_power (str|int|None): name to lookup, attack value to
                match, or None for random selection

        Returns:
            Card: a CreatureCard instance
        """
        stats = {}

        if isinstance(name_or_power, str):
            found = False
            for creature in self._creature_data_base:
                if creature["name"].lower() == name_or_power.lower():
                    stats = creature
                    found = True
                    break

            if not found:
                stats = {"name": name_or_power, "cost": 2,
                         "rarity": "Common", "attack": 2, "health": 2}

        elif isinstance(name_or_power, int):

            candidates = [
                c for c in self._creature_data_base if c["attack"]
                == name_or_power]

            if candidates:
                stats = random.choice(candidates)
            else:
                stats = {"name": f"Creature with {name_or_power} ATK",
                         "cost": name_or_power, "rarity": "Common",
                         "attack": name_or_power, "health": name_or_power}

        else:
            stats = random.choice(self._creature_data_base)

        return CreatureCard(**stats)

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        """Create a SpellCard by name, by cost, or at random.

        Args:
            name_or_power (str|int|None): name to lookup, cost to match, or
                None for random selection

        Returns:
            Card: a SpellCard instance
        """
        stats = {}

        if isinstance(name_or_power, str):
            found = False
            for spell in self._spell_data_base:
                if spell["name"].lower() == name_or_power.lower():
                    stats = spell
                    found = True
                    break

            if not found:
                stats = {"name": name_or_power, "cost": 2,
                         "rarity": "Common", "effect_type": "damage"}

        elif isinstance(name_or_power, int):
            for spell in self._spell_data_base:
                if spell["cost"] == name_or_power:
                    stats = random.choice([s for s in self._spell_data_base
                                           if s["cost"] == name_or_power])
                else:
                    stats = {"name": f"Spell with {name_or_power} Cost",
                             "cost": name_or_power, "rarity": "Common",
                             "effect_type": "damage"}

        else:
            stats = random.choice(self._spell_data_base)

        return SpellCard(**stats)

    def create_artifact(self, name_or_power: str | int | None = None) \
            -> Card:
        """Create an ArtifactCard by name, cost, or randomly.

        Args:
            name_or_power (str|int|None): name or cost or None for random

        Returns:
            Card: an ArtifactCard instance
        """
        stats = {}

        if isinstance(name_or_power, str):
            found = False
            for artifact in self._artifact_data_base:
                if artifact["name"].lower() == name_or_power.lower():
                    stats = artifact
                    found = True
                    break

            if not found:
                stats = {"name": name_or_power, "cost": 2,
                         "rarity": "Common", "durability": 3,
                         "effect": "Default effect"}

        elif isinstance(name_or_power, int):
            for artifact in self._artifact_data_base:
                if artifact["cost"] == name_or_power:
                    stats = random.choice([a for a in self._artifact_data_base
                                           if a["cost"] == name_or_power])
                else:
                    stats = {"name": f"Artifact with {name_or_power} Cost",
                             "cost": name_or_power, "rarity": "Common",
                             "durability": 3,
                             "effect": f"Permanent: +{name_or_power} attack to"
                             " equipped creature."}

        else:
            stats = random.choice(self._artifact_data_base)

        return ArtifactCard(**stats)

    def create_themed_deck(self, size: int) -> Dict:
        """Create a themed deck with creatures, spells, artifacts.

        Args:
            size (int): number of cards to generate for the deck

        Returns:
            Dict: mapping keys 'creatures','spells','artifacts' to lists
        """
        themes = ["Imperium", "Chaos", "Xenos"]
        selected_theme = random.choice(themes)

        deck: Dict[str, List[Card]] = {"creatures": [],
                                       "spells": [],
                                       "artifacts": []}

        for _ in range(size):
            if selected_theme == "Imperium":
                card_type = random.choices(["creature", "spell", "artifact"],
                                           weights=[0.5, 0.3, 0.2])[0]
                if card_type == "creature":
                    deck["creatures"].append(
                        self.create_creature(name_or_power=random.choice(
                            ["Roboute Guilliman",
                             "Imperial Guardsman",
                             "Space Marine Intercessor",
                             "Terminator Captain",
                             "Sister of Battle",
                             "Custodian Guard",
                             "Tech-Priest Dominus",
                             "Skitarii Ranger",
                             "Grey Knight Paladin",
                             "Leman Russ Tank",
                             "Dreadnought",
                             "Imperial Knight",
                             "Commissar",
                             "Saint Celestine"])))

                elif card_type == "spell":
                    deck["spells"].append(
                        self.create_spell(name_or_power=random.choice(
                            ["Smite",
                             "For the Emperor!",
                             "Narthecium Heal",
                             "Null Zone",
                             "Orbital Bombardment",
                             "Guide", "Hammerhand",
                             "Canticles of the Omnissiah",
                             "Synaptic Link",
                             "Combat Stimms",
                             "Executioner",
                             "Plasma Blast"])))
                else:
                    deck["artifacts"].append(
                        self.create_artifact(name_or_power=random.choice(
                            ["Golden Throne",
                             "Thunder Hammer",
                             "Storm Shield",
                             "Teleport Homer",
                             "Power Sword",
                             "Chainsword",
                             "Cameleoline Cloak",
                             "Servo-Arm",
                             "Synapse Node",
                             "Markerlight"])))

            elif selected_theme == "Chaos":
                card_type = random.choices(["creature", "spell", "artifact"],
                                           weights=[0.5, 0.3, 0.2])[0]
                if card_type == "creature":
                    deck["creatures"].append(
                        self.create_creature(name_or_power=random.choice(
                            ["Abaddon the Despoiler",
                             "Mortarion",
                             "Khorne Berzerker",
                             "Plague Marine",
                             "Rubric Marine",
                             "Bloodletter",
                             "Daemonette",
                             "Chaos Cultist",
                             "Heldrake"])))
                elif card_type == "spell":
                    deck["spells"].append(
                        self.create_spell(name_or_power=random.choice(
                            ["Orbital Bombardment",
                             "Doom",
                             "Jinx",
                             "The Horror",
                             "Mind War",
                             "Paroxysm",
                             "Tanglefoot Grenade",
                             "Suppressing Fire",
                             "Psychic Scourge",
                             "Vortex of Doom"])))
                else:
                    deck["artifacts"].append(
                        self.create_artifact(name_or_power=random.choice(
                            ["The Black Blade",
                             "Abaddon's Talon",
                             "Daemon's Eye",
                             "Plague Censer",
                             "Skull of Corruption",
                             "Mark of Chaos",
                             "Chaos Icon",
                             "Warpstone Shard",
                             "Hellforged Sword"])))

            else:
                card_type = random.choices(["creature", "spell", "artifact"],
                                           weights=[0.5, 0.3, 0.2])[0]
                if card_type == "creature":
                    deck["creatures"].append(
                        self.create_creature(name_or_power=random.choice(
                            ["Ghazghkull Thraka",
                             "Ork Boy",
                             "Gretchin",
                             "Nob",
                             "The Swarmlord",
                             "Genestealer",
                             "Carnifex",
                             "Termagant",
                             "Silent King",
                             "Necron Warrior",
                             "Lychguard",
                             "Canoptek Wraith",
                             "Eldar Farseer",
                             "Avatar of Khaine",
                             "Howling Banshee",
                             "Wraithguard",
                             "Commander Farsight",
                             "Fire Warrior",
                             "Crisis Battlesuit",
                             "Kroot Carnivore"])))

                elif card_type == "spell":
                    deck["spells"].append(
                        self.create_spell(name_or_power=random.choice(
                            ["waaagh!",
                             "Warptime",
                             "Da Jump",
                             "Litany of Hate",
                             "Null Zone",
                             "Doom",
                             "Jinx",
                             "The Horror",
                             "Mind War",
                             "Paroxysm",
                             "Tanglefoot Grenade",
                             "Suppressing Fire"])))
                else:
                    deck["artifacts"].append(
                        self.create_artifact(name_or_power=random.choice(
                            ["Banshee Mask",
                             "Ghosthelm",
                             "Markerlight",
                             "Phase Shifter",
                             "Refractor Field",
                             "Force Stave",
                             "Kustom Force Field",
                             "Synapse Node"])))

        return deck

    def get_supported_types(self) -> Dict:
        """Return supported card types and their names.

        Args:
            None: no arguments

        Returns:
            Dict: mapping of type to available names
        """
        return {
            "creature": [c["name"] for c in self._creature_data_base],
            "spell": [s["name"] for s in self._spell_data_base],
            "artifact":
            [a["name"] for a in self._artifact_data_base]
        }

    def get_factory_name(self) -> str:
        """Return the factory implementation name.

        Args:
            None: no arguments

        Returns:
            str: factory name
        """
        return "FantasyCardFactory"
