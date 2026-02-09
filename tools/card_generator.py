#!/usr/bin/env python3
"""
DataDeck Card Generator (Warhammer 40k Ultimate Edition)

A utility to generate sample cards for testing your DataDeck implementation.
This module provides predefined card data and helper functions to create
test cards for your abstract classes and interfaces.

Usage:
    from tools.card_generator import CardGenerator
    
    generator = CardGenerator()
    creature = generator.get_creature("Roboute Guilliman")
    spell = generator.get_spell("Exterminatus")
"""

from typing import Dict, List, Any, Optional
import random


class CardGenerator:
    """
    Generates sample card data for DataDeck testing.
    
    This class provides methods to retrieve predefined card data
    that can be used to test your abstract card implementations.
    """
    
    def __init__(self) -> None:
        """Initialize the card generator with predefined card data."""
        self._creatures = [
            # --- IMPERIUM ---
            {"name": "Roboute Guilliman", "cost": 9, "rarity": "Legendary", "attack": 10, "health": 10},
            {"name": "Imperial Guardsman", "cost": 1, "rarity": "Common", "attack": 1, "health": 1},
            {"name": "Space Marine Intercessor", "cost": 4, "rarity": "Uncommon", "attack": 4, "health": 4},
            {"name": "Terminator Captain", "cost": 6, "rarity": "Rare", "attack": 5, "health": 7},
            {"name": "Sister of Battle", "cost": 3, "rarity": "Common", "attack": 3, "health": 3},
            {"name": "Custodian Guard", "cost": 7, "rarity": "Rare", "attack": 6, "health": 6},
            {"name": "Tech-Priest Dominus", "cost": 5, "rarity": "Rare", "attack": 4, "health": 5},
            {"name": "Skitarii Ranger", "cost": 2, "rarity": "Common", "attack": 2, "health": 2},
            {"name": "Grey Knight Paladin", "cost": 6, "rarity": "Rare", "attack": 5, "health": 5},
            {"name": "Leman Russ Tank", "cost": 7, "rarity": "Rare", "attack": 6, "health": 8},
            {"name": "Dreadnought", "cost": 6, "rarity": "Rare", "attack": 6, "health": 7},
            {"name": "Imperial Knight", "cost": 10, "rarity": "Legendary", "attack": 12, "health": 12},
            {"name": "Commissar", "cost": 3, "rarity": "Uncommon", "attack": 3, "health": 3},
            {"name": "Saint Celestine", "cost": 8, "rarity": "Legendary", "attack": 7, "health": 7},
            
            # --- CHAOS ---
            {"name": "Abaddon the Despoiler", "cost": 9, "rarity": "Legendary", "attack": 10, "health": 9},
            {"name": "Mortarion", "cost": 10, "rarity": "Legendary", "attack": 9, "health": 12},
            {"name": "Magnus the Red", "cost": 10, "rarity": "Legendary", "attack": 12, "health": 8},
            {"name": "Khorne Berzerker", "cost": 4, "rarity": "Uncommon", "attack": 6, "health": 3},
            {"name": "Plague Marine", "cost": 4, "rarity": "Uncommon", "attack": 3, "health": 6},
            {"name": "Rubric Marine", "cost": 4, "rarity": "Uncommon", "attack": 4, "health": 4},
            {"name": "Bloodletter", "cost": 3, "rarity": "Common", "attack": 5, "health": 2},
            {"name": "Daemonette", "cost": 3, "rarity": "Common", "attack": 4, "health": 2},
            {"name": "Chaos Cultist", "cost": 1, "rarity": "Common", "attack": 1, "health": 1},
            {"name": "Heldrake", "cost": 7, "rarity": "Rare", "attack": 7, "health": 7},

            # --- XENOS ---
            {"name": "Ghazghkull Thraka", "cost": 9, "rarity": "Legendary", "attack": 9, "health": 9},
            {"name": "Ork Boy", "cost": 2, "rarity": "Common", "attack": 3, "health": 2},
            {"name": "Gretchin", "cost": 0, "rarity": "Common", "attack": 1, "health": 1},
            {"name": "Nob", "cost": 5, "rarity": "Uncommon", "attack": 5, "health": 4},
            
            {"name": "The Swarmlord", "cost": 9, "rarity": "Legendary", "attack": 9, "health": 9},
            {"name": "Genestealer", "cost": 3, "rarity": "Uncommon", "attack": 5, "health": 3},
            {"name": "Carnifex", "cost": 7, "rarity": "Rare", "attack": 8, "health": 8},
            {"name": "Termagant", "cost": 1, "rarity": "Common", "attack": 2, "health": 1},
            
            {"name": "Silent King", "cost": 10, "rarity": "Legendary", "attack": 8, "health": 10},
            {"name": "Necron Warrior", "cost": 3, "rarity": "Common", "attack": 3, "health": 3},
            {"name": "Lychguard", "cost": 5, "rarity": "Rare", "attack": 5, "health": 6},
            {"name": "Canoptek Wraith", "cost": 4, "rarity": "Uncommon", "attack": 4, "health": 4},
            
            {"name": "Eldar Farseer", "cost": 5, "rarity": "Rare", "attack": 3, "health": 5},
            {"name": "Avatar of Khaine", "cost": 9, "rarity": "Legendary", "attack": 10, "health": 8},
            {"name": "Howling Banshee", "cost": 3, "rarity": "Uncommon", "attack": 4, "health": 2},
            {"name": "Wraithguard", "cost": 6, "rarity": "Rare", "attack": 5, "health": 7},
            
            {"name": "Commander Farsight", "cost": 7, "rarity": "Legendary", "attack": 7, "health": 6},
            {"name": "Fire Warrior", "cost": 2, "rarity": "Common", "attack": 2, "health": 2},
            {"name": "Crisis Battlesuit", "cost": 5, "rarity": "Rare", "attack": 4, "health": 5},
            {"name": "Kroot Carnivore", "cost": 2, "rarity": "Common", "attack": 3, "health": 2},
        ]
        
        self._spells = [
            # --- OFFENSIVE ---
            {"name": "Smite", "cost": 2, "rarity": "Common", "effect_type": "damage"},
            {"name": "Orbital Bombardment", "cost": 7, "rarity": "Legendary", "effect_type": "damage"},
            {"name": "Exterminatus", "cost": 10, "rarity": "Legendary", "effect_type": "damage"},
            {"name": "Frag Grenade", "cost": 1, "rarity": "Common", "effect_type": "damage"},
            {"name": "Psychic Scream", "cost": 4, "rarity": "Rare", "effect_type": "damage"},
            {"name": "Doombolt", "cost": 5, "rarity": "Rare", "effect_type": "damage"},
            {"name": "Executioner", "cost": 6, "rarity": "Rare", "effect_type": "damage"},
            {"name": "Infernal Gaze", "cost": 3, "rarity": "Uncommon", "effect_type": "damage"},
            {"name": "Melta Bomb", "cost": 4, "rarity": "Uncommon", "effect_type": "damage"},
            {"name": "Plasma Blast", "cost": 3, "rarity": "Uncommon", "effect_type": "damage"},
            
            # --- BUFFS ---
            {"name": "For the Emperor!", "cost": 1, "rarity": "Common", "effect_type": "buff"},
            {"name": "Waaagh!", "cost": 6, "rarity": "Legendary", "effect_type": "buff"},
            {"name": "Warptime", "cost": 4, "rarity": "Rare", "effect_type": "buff"},
            {"name": "Guide", "cost": 2, "rarity": "Common", "effect_type": "buff"},
            {"name": "Hammerhand", "cost": 3, "rarity": "Uncommon", "effect_type": "buff"},
            {"name": "Canticles of the Omnissiah", "cost": 2, "rarity": "Uncommon", "effect_type": "buff"},
            {"name": "Synaptic Link", "cost": 3, "rarity": "Uncommon", "effect_type": "buff"},
            {"name": "Da Jump", "cost": 4, "rarity": "Rare", "effect_type": "buff"},
            {"name": "Litany of Hate", "cost": 2, "rarity": "Common", "effect_type": "buff"},
            {"name": "Combat Stimms", "cost": 1, "rarity": "Common", "effect_type": "buff"},

            # --- HEALING / REPAIR ---
            {"name": "Narthecium Heal", "cost": 3, "rarity": "Uncommon", "effect_type": "heal"},
            {"name": "Repair Protocol", "cost": 2, "rarity": "Uncommon", "effect_type": "heal"},
            {"name": "The Flesh is Weak", "cost": 4, "rarity": "Rare", "effect_type": "heal"},
            {"name": "Reanimation Protocols", "cost": 5, "rarity": "Legendary", "effect_type": "heal"},
            {"name": "Catalyst", "cost": 3, "rarity": "Uncommon", "effect_type": "heal"},
            {"name": "Grandfather's Blessing", "cost": 4, "rarity": "Rare", "effect_type": "heal"},
            {"name": "Field Medic", "cost": 2, "rarity": "Common", "effect_type": "heal"},

            # --- DEBUFFS / CONTROL ---
            {"name": "Null Zone", "cost": 5, "rarity": "Rare", "effect_type": "debuff"},
            {"name": "Doom", "cost": 4, "rarity": "Rare", "effect_type": "debuff"},
            {"name": "Jinx", "cost": 3, "rarity": "Uncommon", "effect_type": "debuff"},
            {"name": "The Horror", "cost": 2, "rarity": "Common", "effect_type": "debuff"},
            {"name": "Mind War", "cost": 4, "rarity": "Rare", "effect_type": "debuff"},
            {"name": "Paroxysm", "cost": 3, "rarity": "Uncommon", "effect_type": "debuff"},
            {"name": "Tanglefoot Grenade", "cost": 2, "rarity": "Uncommon", "effect_type": "debuff"},
            {"name": "Suppressing Fire", "cost": 1, "rarity": "Common", "effect_type": "debuff"},
            {"name": "Psychic Scourge", "cost": 3, "rarity": "Uncommon", "effect_type": "damage"},
            {"name": "Vortex of Doom", "cost": 8, "rarity": "Legendary", "effect_type": "damage"},
        ]
        
        self._artifacts = [
            # --- LEGENDARY RELICS ---
            {"name": "Golden Throne", "cost": 10, "rarity": "Legendary", "durability": 10, "effect": "Permanent: You cannot lose the game"},
            {"name": "The Black Blade", "cost": 8, "rarity": "Legendary", "durability": 5, "effect": "Permanent: Destroy any minion damaged by this"},
            {"name": "The Burning Blade", "cost": 7, "rarity": "Legendary", "durability": 4, "effect": "Permanent: +5 attack, ignores armor"},
            {"name": "Armor of Russ", "cost": 6, "rarity": "Legendary", "durability": 6, "effect": "Permanent: Gives equipping creature Invulnerable"},
            {"name": "Gauntlets of Ultramar", "cost": 6, "rarity": "Legendary", "durability": 5, "effect": "Permanent: Double attacks"},
            {"name": "Staff of Tomorrow", "cost": 7, "rarity": "Legendary", "durability": 4, "effect": "Permanent: Look at the top 3 cards of your deck"},
            {"name": "Talisman of Arthas Moloch", "cost": 6, "rarity": "Legendary", "durability": 3, "effect": "Permanent: Immune to Spells"},
            
            # --- RARE WARGEAR ---
            {"name": "Thunder Hammer", "cost": 4, "rarity": "Rare", "durability": 3, "effect": "Permanent: +4 attack to equipped creature"},
            {"name": "Rosarius", "cost": 5, "rarity": "Rare", "durability": 1, "effect": "Permanent: Give a creature Divine Shield"},
            {"name": "Iron Halo", "cost": 4, "rarity": "Rare", "durability": 2, "effect": "Permanent: +2 Health and Divine Shield"},
            {"name": "Jump Pack", "cost": 3, "rarity": "Rare", "durability": 3, "effect": "Permanent: Creature gains Flying"},
            {"name": "Refractor Field", "cost": 4, "rarity": "Rare", "durability": 3, "effect": "Permanent: 50% chance to ignore damage"},
            {"name": "Force Stave", "cost": 4, "rarity": "Rare", "durability": 4, "effect": "Permanent: +2 Attack, +2 Spell Damage"},
            {"name": "Phase Shifter", "cost": 5, "rarity": "Rare", "durability": 3, "effect": "Permanent: Creature ignores Taunt"},
            {"name": "Banshee Mask", "cost": 3, "rarity": "Rare", "durability": 2, "effect": "Permanent: Enemies cannot trigger traps"},
            {"name": "Ghosthelm", "cost": 4, "rarity": "Rare", "durability": 4, "effect": "Permanent: Prevent the first spell damage each turn"},
            
            # --- UNCOMMON GEAR ---
            {"name": "Storm Shield", "cost": 3, "rarity": "Uncommon", "durability": 5, "effect": "Permanent: +3 health to equipped creature"},
            {"name": "Teleport Homer", "cost": 1, "rarity": "Uncommon", "durability": 1, "effect": "Permanent: Summon a Terminator next turn"},
            {"name": "Power Sword", "cost": 3, "rarity": "Uncommon", "durability": 3, "effect": "Permanent: +3 Attack"},
            {"name": "Chainsword", "cost": 2, "rarity": "Uncommon", "durability": 4, "effect": "Permanent: +2 Attack"},
            {"name": "Cameleoline Cloak", "cost": 2, "rarity": "Uncommon", "durability": 3, "effect": "Permanent: Creature has Stealth"},
            {"name": "Servo-Arm", "cost": 3, "rarity": "Uncommon", "durability": 3, "effect": "Permanent: Repair 2 health to Mech at end of turn"},
            {"name": "Kustom Force Field", "cost": 3, "rarity": "Uncommon", "durability": 2, "effect": "Permanent: Adjacent units take -1 damage"},
            {"name": "Synapse Node", "cost": 3, "rarity": "Uncommon", "durability": 4, "effect": "Permanent: Units do not flee"},
            {"name": "Markerlight", "cost": 2, "rarity": "Uncommon", "durability": 3, "effect": "Permanent: +1 Accuracy to ranged attacks"},
            
            # --- COMMON GEAR ---
            {"name": "Auspex Scan", "cost": 2, "rarity": "Common", "durability": 2, "effect": "Permanent: Reveal enemy stealth units"},
            {"name": "Bolter", "cost": 2, "rarity": "Common", "durability": 4, "effect": "Permanent: +2 attack"},
            {"name": "Lasgun", "cost": 1, "rarity": "Common", "durability": 5, "effect": "Permanent: +1 attack"},
            {"name": "Combat Knife", "cost": 0, "rarity": "Common", "durability": 2, "effect": "Permanent: +1 attack"},
            {"name": "Flak Armor", "cost": 1, "rarity": "Common", "durability": 3, "effect": "Permanent: +1 health"},
            {"name": "Choppa", "cost": 1, "rarity": "Common", "durability": 3, "effect": "Permanent: +2 attack"},
            {"name": "Purity Seal", "cost": 1, "rarity": "Common", "durability": 1, "effect": "Permanent: Remove one negative effect"},
            {"name": "Ammo Crate", "cost": 1, "rarity": "Common", "durability": 1, "effect": "Permanent: Reload weapon"},
        ]
    
    def get_creature(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Get creature card data by name.
        
        Args:
            name: The name of the creature card
            
        Returns:
            Dictionary containing creature data, or None if not found
        """
        for creature in self._creatures:
            if creature["name"] == name:
                return creature.copy()
        return None
    
    def get_spell(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Get spell card data by name.
        
        Args:
            name: The name of the spell card
            
        Returns:
            Dictionary containing spell data, or None if not found
        """
        for spell in self._spells:
            if spell["name"] == name:
                return spell.copy()
        return None
    
    def get_artifact(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Get artifact card data by name.
        
        Args:
            name: The name of the artifact card
            
        Returns:
            Dictionary containing artifact data, or None if not found
        """
        for artifact in self._artifacts:
            if artifact["name"] == name:
                return artifact.copy()
        return None
    
    def get_random_creature(self) -> Dict[str, Any]:
        """
        Get a random creature card.
        
        Returns:
            Dictionary containing random creature data
        """
        return random.choice(self._creatures).copy()
    
    def get_random_spell(self) -> Dict[str, Any]:
        """
        Get a random spell card.
        
        Returns:
            Dictionary containing random spell data
        """
        return random.choice(self._spells).copy()
    
    def get_random_artifact(self) -> Dict[str, Any]:
        """
        Get a random artifact card.
        
        Returns:
            Dictionary containing random artifact data
        """
        return random.choice(self._artifacts).copy()
    
    def get_all_creatures(self) -> List[Dict[str, Any]]:
        """
        Get all available creature cards.
        
        Returns:
            List of dictionaries containing all creature data
        """
        return [creature.copy() for creature in self._creatures]
    
    def get_all_spells(self) -> List[Dict[str, Any]]:
        """
        Get all available spell cards.
        
        Returns:
            List of dictionaries containing all spell data
        """
        return [spell.copy() for spell in self._spells]
    
    def get_all_artifacts(self) -> List[Dict[str, Any]]:
        """
        Get all available artifact cards.
        
        Returns:
            List of dictionaries containing all artifact data
        """
        return [artifact.copy() for artifact in self._artifacts]
    
    def get_cards_by_rarity(self, rarity: str) -> Dict[str, List[Dict[str, Any]]]:
        """
        Get all cards of a specific rarity.
        
        Args:
            rarity: The rarity to filter by ("Common", "Uncommon", "Rare", "Legendary")
            
        Returns:
            Dictionary with card types as keys and lists of matching cards as values
        """
        result = {"creatures": [], "spells": [], "artifacts": []}
        
        for creature in self._creatures:
            if creature["rarity"] == rarity:
                result["creatures"].append(creature.copy())
        
        for spell in self._spells:
            if spell["rarity"] == rarity:
                result["spells"].append(spell.copy())
        
        for artifact in self._artifacts:
            if artifact["rarity"] == rarity:
                result["artifacts"].append(artifact.copy())
        
        return result
    
    def get_cards_by_cost(self, max_cost: int) -> Dict[str, List[Dict[str, Any]]]:
        """
        Get all cards with cost less than or equal to max_cost.
        
        Args:
            max_cost: Maximum mana cost to filter by
            
        Returns:
            Dictionary with card types as keys and lists of matching cards as values
        """
        result = {"creatures": [], "spells": [], "artifacts": []}
        
        for creature in self._creatures:
            if creature["cost"] <= max_cost:
                result["creatures"].append(creature.copy())
        
        for spell in self._spells:
            if spell["cost"] <= max_cost:
                result["spells"].append(spell.copy())
        
        for artifact in self._artifacts:
            if artifact["cost"] <= max_cost:
                result["artifacts"].append(artifact.copy())
        
        return result
    
    def generate_random_deck(self, deck_size: int = 10) -> List[Dict[str, Any]]:
        """
        Generate a random deck of cards.
        
        Args:
            deck_size: Number of cards in the deck
            
        Returns:
            List of random card data dictionaries
        """
        all_cards = self._creatures + self._spells + self._artifacts
        deck = []
        
        for _ in range(deck_size):
            card = random.choice(all_cards).copy()
            deck.append(card)
        
        return deck
    
    def list_available_cards(self) -> None:
        """Print all available cards organized by type."""
        print("=== Available Cards (Warhammer 40k) ===\n")
        
        print("Creatures:")
        for creature in self._creatures:
            print(f"  - {creature['name']} ({creature['cost']} mana, {creature['rarity']})")
        
        print("\nSpells:")
        for spell in self._spells:
            print(f"  - {spell['name']} ({spell['cost']} mana, {spell['rarity']})")
        
        print("\nArtifacts:")
        for artifact in self._artifacts:
            print(f"  - {artifact['name']} ({artifact['cost']} mana, {artifact['rarity']})")


def main() -> None:
    """Demonstrate the card generator functionality."""
    generator = CardGenerator()
    
    print("=== DataDeck Card Generator Demo (WH40k Ultimate) ===\n")
    
    # Show specific cards
    primarch = generator.get_creature("Roboute Guilliman")
    orbital_strike = generator.get_spell("Orbital Bombardment")
    golden_throne = generator.get_artifact("Golden Throne")
    
    print("Sample Cards:")
    print(f"Creature: {primarch}")
    print(f"Spell: {orbital_strike}")
    print(f"Artifact: {golden_throne}")
    
    print("\nRandom Cards:")
    print(f"Random Creature: {generator.get_random_creature()}")
    print(f"Random Spell: {generator.get_random_spell()}")
    
    print("\nLegendary Cards:")
    legendary_cards = generator.get_cards_by_rarity("Legendary")
    for card_type, cards in legendary_cards.items():
        if cards:
            print(f"{card_type.capitalize()}: {[card['name'] for card in cards]}")
    
    print("\nLow Cost Cards (3 mana or less):")
    low_cost_cards = generator.get_cards_by_cost(3)
    for card_type, cards in low_cost_cards.items():
        if cards:
            print(f"{card_type.capitalize()}: {len(cards)} cards")
    
    print(f"\nRandom Deck (5 cards): {[card['name'] for card in generator.generate_random_deck(5)]}")


if __name__ == "__main__":
    main()