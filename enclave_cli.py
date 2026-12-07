#!/usr/bin/env python3
"""
Enclave Autobuild System - Interactive CLI

A command-line interface for generating fantasy settlements with
all 6 settlement types: Trading Posts, Villages, Villas, Cities,
Capitals, and Fortifications.
"""

from enclave_autobuild_system import EnclavAutobuildSystem, SettlementType
import json
import sys


class EnclaveCLI:
    """Interactive CLI for Enclave Autobuild System"""
    
    def __init__(self):
        self.system = EnclavAutobuildSystem()
        self.last_settlement = None
    
    def clear_screen(self):
        """Clear terminal screen"""
        print("\n" * 2)
    
    def print_header(self, text):
        """Print formatted header"""
        print("=" * 70)
        print(f"  {text}")
        print("=" * 70)
    
    def print_menu(self, options, title="MENU"):
        """Print menu options"""
        self.print_header(title)
        for key, (label, _) in options.items():
            print(f"  {key}. {label}")
        print("=" * 70)
    
    def settlement_type_menu(self):
        """Menu for selecting settlement type"""
        options = {
            '1': ("Trading Post (Puesto Comercial)", SettlementType.TRADING_POST),
            '2': ("Village (Pueblo)", SettlementType.VILLAGE),
            '3': ("Villa (Villa)", SettlementType.VILLA),
            '4': ("City (Ciudad)", SettlementType.CITY),
            '5': ("Capital (Capital)", SettlementType.CAPITAL),
            '6': ("Fortification (Fortaleza)", SettlementType.FORTIFICATION),
            '0': ("Back to Main Menu", None),
        }
        
        self.print_menu(options, "SELECT SETTLEMENT TYPE")
        choice = input("  Enter your choice (0-6): ").strip()
        
        if choice in options:
            return options[choice][1]
        else:
            print("  ✗ Invalid choice. Please try again.")
            return None
    
    def get_seed_input(self):
        """Get seed input from user"""
        print("\n" + "=" * 70)
        print("  SEED OPTIONS:")
        print("  1. Random (press Enter)")
        print("  2. Enter a specific number (e.g., 42, 6578)")
        print("  3. Use settlement type name (e.g., 'fortress')")
        print("=" * 70)
        
        seed_input = input("  Enter seed or press Enter for random: ").strip()
        
        if not seed_input:
            return None
        
        # Try to convert to integer
        try:
            seed = int(seed_input)
            print(f"  ✓ Using seed: {seed}")
            return seed
        except ValueError:
            # Use string as seed by hashing it
            seed = hash(seed_input) % 1000000
            print(f"  ✓ Using seed from '{seed_input}': {seed}")
            return seed
    
    def display_settlement(self, settlement, show_full=True):
        """Display settlement information"""
        self.print_header(f"{settlement.settlement_type.name}")
        
        # Basic info
        print(f"\nName: {settlement.name}")
        print(f"Location: {settlement.location}")
        print(f"Age: {settlement.age}")
        print(f"Size: {settlement.size}")
        
        # Type-specific info
        if hasattr(settlement, 'districts'):
            print(f"Districts: {len(settlement.districts)}")
            for i, district in enumerate(settlement.districts[:3], 1):
                print(f"  {i}. {district.get('name', 'Unknown')}")
            if len(settlement.districts) > 3:
                print(f"  ... and {len(settlement.districts) - 3} more")
        
        if hasattr(settlement, 'garrison_size'):
            print(f"Garrison: {settlement.garrison_size} ({settlement.garrison_soldiers} soldiers)")
            if hasattr(settlement, 'purpose'):
                print(f"Purpose: {settlement.purpose}")
        
        if hasattr(settlement, 'shops'):
            print(f"Shops: {len(settlement.shops)}")
        
        if hasattr(settlement, 'services'):
            print(f"Services: {len(settlement.services)}")
        
        # Full lore
        if show_full:
            print("\n" + "-" * 70)
            print("NARRATIVE:")
            print("-" * 70)
            print(f"\n{settlement.lore}\n")
        else:
            # Preview
            lore_preview = settlement.lore[:200] + "..." if len(settlement.lore) > 200 else settlement.lore
            print(f"\n{lore_preview}\n")
    
    def export_settlement(self, settlement):
        """Export settlement to file"""
        print("\n" + "=" * 70)
        print("  EXPORT OPTIONS:")
        print("  1. JSON format (.json)")
        print("  2. Text format (.txt)")
        print("  3. Both formats")
        print("  0. Cancel")
        print("=" * 70)
        
        choice = input("  Select export format (0-3): ").strip()
        
        if choice == '1':
            filename = f"{settlement.name.replace(' ', '_').lower()}.json"
            json_data = self.system.export_to_json(settlement)
            with open(filename, 'w') as f:
                f.write(json_data)
            print(f"  ✓ Exported to {filename}")
        
        elif choice == '2':
            filename = f"{settlement.name.replace(' ', '_').lower()}.txt"
            text_data = self.system.export_to_text(settlement)
            with open(filename, 'w') as f:
                f.write(text_data)
            print(f"  ✓ Exported to {filename}")
        
        elif choice == '3':
            json_file = f"{settlement.name.replace(' ', '_').lower()}.json"
            text_file = f"{settlement.name.replace(' ', '_').lower()}.txt"
            
            json_data = self.system.export_to_json(settlement)
            text_data = self.system.export_to_text(settlement)
            
            with open(json_file, 'w') as f:
                f.write(json_data)
            with open(text_file, 'w') as f:
                f.write(text_data)
            
            print(f"  ✓ Exported to {json_file} and {text_file}")
        
        elif choice == '0':
            print("  Cancelled.")
        else:
            print("  ✗ Invalid choice.")
    
    def batch_generation(self):
        """Generate multiple settlements at once"""
        print("\n" + "=" * 70)
        print("  BATCH GENERATION")
        print("=" * 70)
        
        try:
            count = int(input("  How many settlements? (1-100): ").strip())
            if count < 1 or count > 100:
                print("  ✗ Please enter a number between 1 and 100")
                return
        except ValueError:
            print("  ✗ Invalid number")
            return
        
        # Choose settlement type
        stype = self.settlement_type_menu()
        if stype is None:
            return
        
        seed = self.get_seed_input()
        
        print(f"\n  Generating {count} {stype.name}s...")
        settlements = self.system.generate_multiple(count, stype)
        
        print(f"  ✓ Generated {len(settlements)} settlements\n")
        
        # Display summary
        for i, settlement in enumerate(settlements[:5], 1):
            print(f"  {i}. {settlement.name:30} | {settlement.location}")
        
        if len(settlements) > 5:
            print(f"  ... and {len(settlements) - 5} more")
        
        # Export option
        export = input("\n  Export to file? (y/n): ").strip().lower()
        if export == 'y':
            json_file = f"settlements_batch_{count}.json"
            with open(json_file, 'w') as f:
                data = [json.loads(self.system.export_to_json(s)) for s in settlements]
                json.dump(data, f, indent=2, default=str)
            print(f"  ✓ Exported to {json_file}")
    
    def run_main_menu(self):
        """Main menu loop"""
        while True:
            self.clear_screen()
            self.print_header("ENCLAVE AUTOBUILD SYSTEM - INTERACTIVE CLI")
            
            options = {
                '1': ("Generate Single Settlement", self.generate_single),
                '2': ("Generate Batch of Settlements", self.batch_generation),
                '3': ("View Last Settlement", self.view_last),
                '0': ("Exit", None),
            }
            
            self.print_menu(options, "MAIN MENU")
            choice = input("  Enter your choice (0-3): ").strip()
            
            if choice == '1':
                self.generate_single()
            elif choice == '2':
                self.batch_generation()
            elif choice == '3':
                if self.last_settlement:
                    self.display_settlement(self.last_settlement)
                else:
                    print("\n  ✗ No settlement generated yet.")
                input("\n  Press Enter to continue...")
            elif choice == '0':
                print("\n  Thank you for using Enclave Autobuild System!")
                print("  Goodbye!\n")
                break
            else:
                print("  ✗ Invalid choice. Please try again.")
                input("\n  Press Enter to continue...")
    
    def generate_single(self):
        """Generate a single settlement"""
        # Select type
        stype = self.settlement_type_menu()
        if stype is None:
            return
        
        # Get seed
        seed = self.get_seed_input()
        
        # Generate
        print("\n  Generating settlement...")
        settlement = self.system.generate_settlement(settlement_type=stype, seed=seed)
        self.last_settlement = settlement
        
        # Display
        self.display_settlement(settlement, show_full=True)
        
        # Menu for actions
        while True:
            print("=" * 70)
            print("  ACTIONS:")
            print("  1. Export this settlement")
            print("  2. Generate another")
            print("  3. Return to main menu")
            print("=" * 70)
            
            choice = input("  Enter your choice (1-3): ").strip()
            
            if choice == '1':
                self.export_settlement(settlement)
            elif choice == '2':
                self.generate_single()
                return
            elif choice == '3':
                return
            else:
                print("  ✗ Invalid choice.")
    
    def view_last(self):
        """View the last generated settlement"""
        if self.last_settlement:
            self.display_settlement(self.last_settlement, show_full=True)
        else:
            print("\n  ✗ No settlement has been generated yet.")
        
        input("\n  Press Enter to continue...")


def main():
    """Main entry point"""
    cli = EnclaveCLI()
    
    try:
        cli.run_main_menu()
    except KeyboardInterrupt:
        print("\n\n  Interrupted. Goodbye!")
        sys.exit(0)


if __name__ == '__main__':
    main()
