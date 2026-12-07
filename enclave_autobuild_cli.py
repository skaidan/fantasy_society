#!/usr/bin/env python3
"""
Enclave Autobuild CLI
Interactive command-line interface for the Enclave Autobuild System
"""

import sys
import json
from pathlib import Path
from enclave_autobuild_system import (
    EnclavAutobuildSystem,
    SettlementType
)


class EnclaveCLI:
    """Command-line interface for settlement generation"""
    
    def __init__(self):
        self.system = EnclavAutobuildSystem()
        self.last_settlement = None
    
    def print_header(self):
        """Print welcome header"""
        print("\n" + "=" * 70)
        print("ENCLAVE AUTOBUILD SYSTEM - Interactive Generator".center(70))
        print("=" * 70 + "\n")
    
    def print_menu(self):
        """Print main menu"""
        print("""
MAIN MENU:
  1. Generate Single Settlement
  2. Generate Multiple Settlements
  3. View Last Generated Settlement
  4. Export Settlement
  5. Settings & Options
  6. Help
  0. Exit

Please select an option (0-6): """, end="")
    
    def show_settlement_types(self):
        """Show available settlement types"""
        print("\nAVAILABLE SETTLEMENT TYPES:")
        types = list(SettlementType)
        for i, stype in enumerate(types, 1):
            print(f"  {i}. {stype.name.title()} ({stype.value})")
        print(f"  {len(types) + 1}. Random")
        print(f"  0. Cancel")
        return types
    
    def select_settlement_type(self):
        """Interactive settlement type selection"""
        types = self.show_settlement_types()
        
        while True:
            try:
                choice = int(input("\nSelect settlement type (0 to cancel): "))
                if choice == 0:
                    return None
                elif 1 <= choice <= len(types):
                    return types[choice - 1]
                elif choice == len(types) + 1:
                    return None  # Random
                else:
                    print("Invalid selection. Please try again.")
            except ValueError:
                print("Please enter a valid number.")
    
    def generate_single(self):
        """Generate a single settlement"""
        print("\n" + "-" * 70)
        print("GENERATE SINGLE SETTLEMENT")
        print("-" * 70)
        
        # Select type
        settlement_type = self.select_settlement_type()
        
        # Get name
        name = input("\nEnter settlement name (or press Enter for random): ").strip()
        if not name:
            name = None
        
        # Get seed option
        seed_input = input("Enter seed for reproducibility (or press Enter for random): ").strip()
        seed = None
        if seed_input:
            try:
                seed = int(seed_input)
            except ValueError:
                print("Invalid seed, using random.")
        
        # Generate
        print("\nGenerating settlement...")
        try:
            self.last_settlement = self.system.generate_settlement(
                settlement_type=settlement_type,
                name=name,
                seed=seed
            )
            
            # Display
            print("\n✓ Settlement generated successfully!\n")
            self.display_settlement_summary(self.last_settlement)
            
        except NotImplementedError as e:
            print(f"\n✗ Error: {e}")
            print("(Currently only Trading Posts are fully implemented)")
    
    def generate_multiple(self):
        """Generate multiple settlements"""
        print("\n" + "-" * 70)
        print("GENERATE MULTIPLE SETTLEMENTS")
        print("-" * 70)
        
        # Select type
        settlement_type = self.select_settlement_type()
        
        # Get count
        while True:
            try:
                count = int(input("\nHow many settlements to generate? (1-100): "))
                if 1 <= count <= 100:
                    break
                print("Please enter a number between 1 and 100.")
            except ValueError:
                print("Please enter a valid number.")
        
        # Generate
        print(f"\nGenerating {count} settlements...")
        try:
            settlements = self.system.generate_multiple(count, settlement_type=settlement_type)
            self.last_settlement = settlements[-1]  # Save last one
            
            # Display summary
            print(f"\n✓ Generated {count} settlements!\n")
            print("SUMMARY:")
            for i, settlement in enumerate(settlements, 1):
                print(f"{i:3d}. {settlement.name:30s} | {settlement.location:30s} | Size: {settlement.size}")
            
        except NotImplementedError as e:
            print(f"\n✗ Error: {e}")
    
    def view_settlement(self):
        """View last generated settlement"""
        if not self.last_settlement:
            print("\n✗ No settlement generated yet. Generate one first.")
            return
        
        print("\n" + "=" * 70)
        self.display_full_settlement(self.last_settlement)
        print("=" * 70)
    
    def display_settlement_summary(self, settlement):
        """Display complete settlement information"""
        print("\n" + "=" * 90)
        print(f"SETTLEMENT: {settlement.name}".center(90))
        print("=" * 90)
        
        # BASIC INFO
        print("\n📍 BASIC INFORMATION")
        print("-" * 90)
        print(f"  Type:              {settlement.settlement_type.name}")
        print(f"  Seed:              {settlement.seed}")
        print(f"  Location:          {settlement.location}")
        print(f"  Size:              {settlement.size}")
        print(f"  Age:               {settlement.age}")
        
        # PASO 1 - SPECIFIC INFO
        print("\n📋 PASO 1: BASIC DETAILS")
        print("-" * 90)
        print(f"  Specialty:         {settlement.specialty}")
        print(f"  Visitor Flow:      {settlement.visitor_flow}")
        if hasattr(settlement, 'condition') and settlement.condition:
            print(f"  Condition:         {settlement.condition}")
        if hasattr(settlement, 'fortification_type') and settlement.fortification_type:
            print(f"  Fortification Type: {settlement.fortification_type}")
        
        # PASO 2 - COMMUNITY INFO
        print("\n👥 PASO 2: COMMUNITY CHARACTERISTICS")
        print("-" * 90)
        if hasattr(settlement, 'demographics') and settlement.demographics:
            print(f"  Demographics:      {settlement.demographics}")
        if hasattr(settlement, 'population_density') and settlement.population_density:
            print(f"  Population:        {settlement.population_density}")
        if hasattr(settlement, 'leadership') and settlement.leadership:
            print(f"  Leadership:        {settlement.leadership}")
        if hasattr(settlement, 'law_enforcement') and settlement.law_enforcement:
            print(f"  Law Enforcement:   {settlement.law_enforcement}")
        print(f"  Attitude:          {settlement.attitude}")
        print(f"  Crime Rate:        {settlement.crime_rate}")
        print(f"  Wealth:            {settlement.wealth}")
        
        # MILITARY INFO (for Fortifications)
        if hasattr(settlement, 'garrison_size') and settlement.garrison_size:
            print("\n🎖️  MILITARY INFORMATION")
            print("-" * 90)
            print(f"  Garrison Size:     {settlement.garrison_size}")
            if hasattr(settlement, 'garrison_soldiers'):
                print(f"  Soldiers:          {settlement.garrison_soldiers}")
            if hasattr(settlement, 'purpose') and settlement.purpose:
                print(f"  Purpose:           {settlement.purpose}")
            if hasattr(settlement, 'morale') and settlement.morale:
                print(f"  Morale:            {settlement.morale}")
        
        # PASO 3 - ESTABLISHMENTS
        print("\n🏢 PASO 3: ESTABLISHMENTS")
        print("-" * 90)
        
        if settlement.shops:
            print(f"  Shops ({len(settlement.shops)}):")
            for shop in settlement.shops:
                print(f"    • {shop}")
        else:
            print(f"  Shops: None")
        
        if settlement.services:
            print(f"\n  Services ({len(settlement.services)}):")
            for service in settlement.services:
                print(f"    • {service}")
        else:
            print(f"\n  Services: None")
        
        if settlement.worship_places:
            print(f"\n  Worship Places ({len(settlement.worship_places)}):")
            for place in settlement.worship_places:
                print(f"    • {place}")
        else:
            print(f"\n  Worship Places: None")
        
        # MILITARY FEATURES (for Fortifications)
        if hasattr(settlement, 'military_features') and settlement.military_features:
            print(f"\n  Military Features ({len(settlement.military_features)}):")
            for feature in settlement.military_features:
                print(f"    • {feature}")
        
        if hasattr(settlement, 'support_features') and settlement.support_features:
            print(f"\n  Support Features ({len(settlement.support_features)}):")
            for feature in settlement.support_features:
                print(f"    • {feature}")
        
        # LORE/NARRATIVE
        if settlement.lore:
            print("\n📖 NARRATIVE (LORE)")
            print("-" * 90)
            print(settlement.lore)
        
        print("\n" + "=" * 90)
    
    def display_full_settlement(self, settlement):
        """Display complete settlement details"""
        print("\nFULL SETTLEMENT DETAILS:")
        print("-" * 70)
        
        # Basic info
        print(f"\nNAME: {settlement.name}")
        print(f"TYPE: {settlement.settlement_type.name}")
        print(f"SEED: {settlement.seed}")
        
        # Paso 1
        print("\nPASO 1: INFORMACIÓN BÁSICA")
        print(f"  Location: {settlement.location}")
        print(f"  Age: {settlement.age}")
        print(f"  Specialty: {settlement.specialty}")
        print(f"  Visitor Flow: {settlement.visitor_flow}")
        print(f"  Condition: {settlement.condition}")
        print(f"  Size: {settlement.size}")
        
        # Paso 2
        print("\nPASO 2: COMUNIDAD")
        print(f"  Demographics: {settlement.demographics}")
        print(f"  Population Density: {settlement.population_density}")
        print(f"  Leadership: {settlement.leadership}")
        print(f"  Law Enforcement: {settlement.law_enforcement}")
        print(f"  Crime Rate: {settlement.crime_rate}")
        print(f"  Wealth: {settlement.wealth}")
        print(f"  Attitude: {settlement.attitude}")
        
        # Paso 3
        print("\nPASO 3: LUGARES DE INTERÉS")
        print(f"\n  Shops ({len(settlement.shops)}):")
        for shop in settlement.shops:
            print(f"    - {shop}")
        
        print(f"\n  Services ({len(settlement.services)}):")
        for service in settlement.services:
            print(f"    - {service}")
        
        print(f"\n  Worship Places ({len(settlement.worship_places)}):")
        for place in settlement.worship_places:
            print(f"    - {place}")
        
        # Modifiers
        if settlement.modifiers:
            print("\nMODIFIERS:")
            for key, value in settlement.modifiers.items():
                print(f"  {key}: {value:+d}")
        
        # Lore
        if settlement.lore:
            print("\nNARRATIVE LORE:")
            print("-" * 70)
            print(settlement.lore)
    
    def export_settlement(self):
        """Export last settlement"""
        if not self.last_settlement:
            print("\n✗ No settlement to export. Generate one first.")
            return
        
        print("\n" + "-" * 70)
        print("EXPORT SETTLEMENT")
        print("-" * 70)
        print("\nEXPORT FORMAT:")
        print("  1. JSON")
        print("  2. Text/Narrative")
        print("  3. Both (JSON + Text)")
        print("  0. Cancel")
        
        choice = input("\nSelect format (0-3): ").strip()
        
        if choice == "0":
            return
        elif choice == "1":
            content = self.system.export_to_json(self.last_settlement)
            filename = f"{self.last_settlement.name.replace(' ', '_')}.json"
        elif choice == "2":
            content = self.system.export_to_text(self.last_settlement)
            filename = f"{self.last_settlement.name.replace(' ', '_')}.txt"
        elif choice == "3":
            # Create both
            json_content = self.system.export_to_json(self.last_settlement)
            text_content = self.system.export_to_text(self.last_settlement)
            
            # Save JSON
            json_file = f"enclave_autobuild/{self.last_settlement.name.replace(' ', '_')}.json"
            Path("enclave_autobuild").mkdir(exist_ok=True)
            with open(json_file, 'w', encoding='utf-8') as f:
                f.write(json_content)
            
            # Save Text
            text_file = f"enclave_autobuild/{self.last_settlement.name.replace(' ', '_')}.txt"
            with open(text_file, 'w', encoding='utf-8') as f:
                f.write(text_content)
            
            print(f"\n✓ Exported to both formats:")
            print(f"  - {json_file}")
            print(f"  - {text_file}")
            return
        else:
            print("Invalid selection.")
            return
        
        # Save file
        Path("enclave_autobuild").mkdir(exist_ok=True)
        filepath = f"enclave_autobuild/{filename}"
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"\n✓ Exported to: {filepath}")
    
    def show_help(self):
        """Show help information"""
        help_text = """
HELP & INFORMATION
==================

This system generates complete fantasy settlements based on the
Enclaves Espectaculares generation tables from enclaves.md.

SETTLEMENT TYPES:
  - Trading Posts (Puestos Comerciales)
  - Villages (Pueblos)
  - Villas
  - Cities (Ciudades)
  - Capitals (Capitales)
  - Fortifications (Fortificaciones)

FEATURES:
  ✓ Dice-based generation with modifiers
  ✓ Reproducible with seed values
  ✓ Multiple export formats (JSON, Text, Both)
  ✓ Batch generation of settlements
  ✓ Interactive CLI menu

GENERATION PROCESS (Pasos):
  Paso 1: Información Básica
    - Location, Age, Specialty, Visitor Flow, Condition, Size
  
  Paso 2: Comunidad
    - Demographics, Population Density, Leadership, Law Enforcement
    - Crime Rate, Wealth, Attitude
  
  Paso 3: Lugares de Interés
    - Shops, Services, Worship Places

SEEDS:
  Use a specific seed to get reproducible results.
  Same seed = same settlement every time.

For more information, see the documentation files included.
        """
        print(help_text)
    
    def run(self):
        """Run the interactive CLI"""
        self.print_header()
        
        while True:
            self.print_menu()
            choice = input().strip()
            
            if choice == "0":
                print("\nThank you for using Enclave Autobuild System!")
                print("Goodbye! 🎲\n")
                break
            elif choice == "1":
                self.generate_single()
            elif choice == "2":
                self.generate_multiple()
            elif choice == "3":
                self.view_settlement()
            elif choice == "4":
                self.export_settlement()
            elif choice == "5":
                print("\n[Settings menu would go here - not yet implemented]")
            elif choice == "6":
                self.show_help()
            else:
                print("\n✗ Invalid selection. Please try again.")


def main():
    """Main entry point"""
    cli = EnclaveCLI()
    cli.run()


if __name__ == "__main__":
    main()
