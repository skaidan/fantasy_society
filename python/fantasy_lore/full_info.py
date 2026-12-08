#!/usr/bin/env python3
"""
Enclave Autobuild - Full Info Display
Generates a settlement and displays ALL available information
Usage: python -m fantasy_lore.full_info [settlement_type] [seed]
"""

import sys
import argparse
from .autobuild_system import EnclavAutobuildSystem, SettlementType
from .autobuild_cli import EnclaveCLI


def parse_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description='Generate and display complete settlement information',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m fantasy_lore.full_info FORTIFICATION 6578
  python -m fantasy_lore.full_info VILLAGE 1234
  python -m fantasy_lore.full_info CITY --seed 9999
  python -m fantasy_lore.full_info --type CAPITAL --seed 777
  python -m fantasy_lore.full_info  # Random settlement with random seed
        """
    )
    
    parser.add_argument(
        'settlement_type',
        nargs='?',
        help='Settlement type: TRADING_POST, VILLAGE, VILLA, CITY, CAPITAL, FORTIFICATION (or use --type)'
    )
    
    parser.add_argument(
        'seed',
        nargs='?',
        type=int,
        help='Seed for reproducibility (or use --seed)'
    )
    
    parser.add_argument(
        '--type', '-t',
        dest='type_flag',
        help='Settlement type (alternative to positional argument)'
    )
    
    parser.add_argument(
        '--seed', '-s',
        type=int,
        dest='seed_flag',
        help='Seed for reproducibility (alternative to positional argument)'
    )
    
    return parser.parse_args()


def get_settlement_type(type_str):
    """Convert string to SettlementType"""
    if not type_str:
        return None
    
    type_str = type_str.upper()
    
    for stype in SettlementType:
        if stype.name == type_str:
            return stype
    
    # Try alternative names
    alternatives = {
        'FORT': SettlementType.FORTIFICATION,
        'FORTIFICATION': SettlementType.FORTIFICATION,
        'TRADING_POST': SettlementType.TRADING_POST,
        'TRADING': SettlementType.TRADING_POST,
        'POST': SettlementType.TRADING_POST,
        'VILLAGE': SettlementType.VILLAGE,
        'PUEBLO': SettlementType.VILLAGE,
        'VILLA': SettlementType.VILLA,
        'CITY': SettlementType.CITY,
        'CIUDAD': SettlementType.CITY,
        'CAPITAL': SettlementType.CAPITAL,
    }
    
    if type_str in alternatives:
        return alternatives[type_str]
    
    return None


def main():
    args = parse_args()
    
    # Determine settlement type
    settlement_type = None
    if args.type_flag:
        settlement_type = get_settlement_type(args.type_flag)
    elif args.settlement_type:
        settlement_type = get_settlement_type(args.settlement_type)
    
    # Determine seed
    seed = None
    if args.seed_flag is not None:
        seed = args.seed_flag
    elif args.seed is not None:
        seed = args.seed
    
    # Generate settlement
    system = EnclavAutobuildSystem()
    settlement = system.generate_settlement(settlement_type=settlement_type, seed=seed)
    
    # Display using CLI
    cli = EnclaveCLI()
    cli.display_settlement_summary(settlement)


if __name__ == '__main__':
    main()
