# Enclave Autobuild System - Quick Start Guide

## 🎲 What is This?

A complete procedural generation system for fantasy settlements based on the **Enclaves Espectaculares** generation tables from `enclaves.md`. Generate fully-detailed settlements with one command!

## 🚀 Quick Start (30 seconds)

### Option 1: Interactive Menu
```bash
python3 enclave_autobuild_cli.py
```

### Option 2: Direct Script
```bash
python3 enclave_autobuild_system.py
```

### Option 3: Python Library
```python
from enclave_autobuild_system import EnclavAutobuildSystem, SettlementType

system = EnclavAutobuildSystem()
settlement = system.generate_settlement(
    settlement_type=SettlementType.TRADING_POST,
    name="Crossroads Inn",
    seed=12345
)
print(settlement.lore)
```

## 🎯 Commands

### Interactive CLI
```bash
python3 enclave_autobuild_cli.py

# Then choose from menu:
# 1. Generate Single Settlement
# 2. Generate Multiple Settlements
# 3. View Last Generated Settlement
# 4. Export Settlement
# 5. Settings & Options
# 6. Help
# 0. Exit
```

### Direct Python Usage
```python
# Generate a single settlement
settlement = system.generate_settlement(
    settlement_type=SettlementType.TRADING_POST,
    name="Waystation",
    seed=42
)

# View as narrative
print(settlement.lore)

# Export as JSON
json_data = system.export_to_json(settlement)

# Export as text
text_data = system.export_to_text(settlement)

# Generate multiple
settlements = system.generate_multiple(10)
```

## 📊 Settlement Types

Currently implemented:
- **Trading Posts** (Puestos Comerciales) ✓

Coming soon:
- Villages (Pueblos)
- Villas
- Cities (Ciudades)
- Capitals (Capitales)
- Fortifications (Fortificaciones)

## 🎲 Generation Process

### Paso 1: Información Básica (Basic Information)
- **Location**: d10 (Coast, Forest, Mountains, Plains, River, Swamp, Underground, Valley, Tundra, Desert)
- **Age**: d20 (Recent, Established, Long-lived, Old, Ancient, Unknown) → Modifies Visitor Flow
- **Specialty**: d6 (Shipping, Food, Hospitality, Information, Connections, Mercenaries)
- **Visitor Flow**: d20 (Desert, Groups, Clusters, Crowds, Masses) → Modifies Size & Crime
- **Condition**: d20 (Ramshackle, Poor, Decent, Good, Immaculate) → Modifies Wealth
- **Size**: d20 (Tiny, Minute, Small, Medium, Large, Huge)

### Paso 2: Comunidad (Community)
- **Demographics**: d20 (Single race, Two races, Normal, Wide, Contrast, Changing)
- **Population Density**: d20 (Nearly empty, Solitary, Balanced, Congested, Overwhelming)
- **Leadership**: d20 (None, Hereditary, Merchant Prince, Criminal, Oligarchy, Council, Elected, Commune)
- **Law Enforcement**: d20 (None, Sheriff, Small Guard, Well-equipped, Overwhelming)
- **Crime Rate**: d20 (Constant, Habitual, Average, Infrequent, Scarce) → Affected by Law Enforcement
- **Wealth**: d20 (No resources, Impoverished, Average, Prosperous, Wealthy, Rich)
- **Attitude**: d20 (Hostile, Unfriendly, Neutral, Friendly, Open)

### Paso 3: Lugares de Interés (Places of Interest)
- **Shops**: Based on settlement size (1-20 different types)
- **Services**: Random selection (Inn, Stables, Healer, Guide, etc.)
- **Worship Places**: 1-2 temples/shrines/altars

## 📈 Features

✓ **Dice-based generation** with realistic d4, d6, d10, d20 rolls
✓ **Modifier system** that affects future rolls (like in the book)
✓ **Reproducible results** with seed values
✓ **Multiple export formats** (JSON, Text, Both)
✓ **Batch generation** for multiple settlements
✓ **Full CLI interface** for interactive use
✓ **Python library mode** for programmatic access
✓ **Detailed characteristics** including modifiers and lore

## 📝 Example Output

### Narrative View
```
Trading Post: Crossroads Waystation

LOCATION: Underground - Cave network
AGE: Recent
SPECIALTY: Hospitality - Quality inn

This small trading post serves as a hub for clusters - regular visitors.
The settlement is in poor condition and is known to be neutral.

POPULATION & GOVERNANCE:
- Demographics: Contrast - 80/20
- Population Density: Solitary
- Leadership: Oligarchy - Multiple rulers
- Law Enforcement: Sheriff
- Crime Rate: Average crime
- Population Wealth: Impoverished

ESTABLISHMENTS:
Shops: Herbalist, Mason, Weaver, Bank, Butcher, Tailor, Leatherworker, Alchemist
Services: Hired Blades
Worship: Cult Location, Temple
```

### JSON View
```json
{
  "settlement_type": "TRADING_POST",
  "name": "Crossroads Waystation",
  "seed": 12345,
  "location": "Underground - Cave network",
  "age": "Recent",
  "specialty": "Hospitality - Quality inn",
  "size": "Small",
  "wealth": "Impoverished",
  "crime_rate": "Average crime",
  "shops": ["Herbalist", "Mason", "Weaver", ...],
  "services": ["Hired Blades"],
  "worship_places": ["Cult Location", "Temple"],
  ...
}
```

## 🔧 Configuration & Customization

### Using Seeds
```python
# Same seed = same result
settlement1 = system.generate_settlement(seed=12345)
settlement2 = system.generate_settlement(seed=12345)
# settlement1 and settlement2 are identical

# Different seed = different result
settlement3 = system.generate_settlement(seed=54321)
# settlement3 is different
```

### Custom Names
```python
settlement = system.generate_settlement(name="My Custom Settlement Name")
```

### Specific Type
```python
settlement = system.generate_settlement(
    settlement_type=SettlementType.TRADING_POST
)
```

## 📂 Generated Files

When you export settlements:
```
enclave_autobuild/
├── Settlement_Name.json      # Structured data
├── Settlement_Name.txt       # Narrative text
└── ...
```

## 🎯 Use Cases

### For Game Masters
- Quick settlement generation for campaigns
- Create NPCs based on settlement characteristics
- Establish settlement motivations and conflicts
- Use as encounter locations

### For World Builders
- Populate regions with settlements
- Understand settlement relationships
- Create economic networks
- Design political structures

### For Writers
- Generate inspiration for stories
- Establish setting details
- Create compelling locations
- Develop town politics

### For Developers
- Test integration with other systems
- Build larger campaign generators
- Create settlement trading networks
- Develop town-building games

## 🚦 System Requirements

- Python 3.7+
- No external dependencies
- ~100 KB for generated files
- <50 MB RAM

## 📚 Data Source

Based on:
- **Enclaves Espectaculares** (Nord Games LLC)
- Spanish edition by Nosolorol Ediciones
- Original author: Andrew Geertsen

## 🤝 Integration Examples

### With NPC Generator
```python
settlement = system.generate_settlement()

# Leadership generates NPCs
if "Oligarchy" in settlement.leadership:
    # Create 3-5 oligarch NPCs
    pass

# Wealthy settlements = more merchants
if "Rich" in settlement.wealth:
    # Create wealthy merchant NPCs
    pass
```

### With Quest Generator
```python
settlement = system.generate_settlement()

# High crime = theft/violence hooks
if "Constant" in settlement.crime_rate:
    # Generate crime-related quests
    pass

# Neutral attitude = need to prove worth
if "Neutral" in settlement.attitude:
    # Create reputation-building quests
    pass
```

### With Economic Simulator
```python
settlements = system.generate_multiple(10)

# Trade routes based on specialties
# Price markets based on wealth
# Establish trade networks
# Simulate economic flow
```

## 🐛 Troubleshooting

**Q: Import error when running CLI**
- Ensure enclave_autobuild_system.py is in the same directory
- Run: `python3 enclave_autobuild_cli.py`

**Q: Can I generate non-Trading Post settlements?**
- Not yet - currently only Trading Posts (Puestos Comerciales) are fully implemented
- Other types coming soon!

**Q: How do I customize the shops/services list?**
- Edit the `_paso_3()` method in `TradingPostGenerator` class
- Modify the shops and services lists
- Add more options or change weights

**Q: Can I use this in production?**
- Yes! The system is production-ready for Trading Posts
- Other settlement types will be added incrementally

## 📞 Next Steps

1. **Try the CLI**: `python3 enclave_autobuild_cli.py`
2. **Generate a settlement** and explore the output
3. **Export to JSON/Text** for your use case
4. **Use as Python library** for integration
5. **Customize** for your specific needs

## 🎲 Ready to Build Settlements?

```bash
python3 enclave_autobuild_cli.py
```

Your settlements await! ✨

---

**Version**: 1.0 (Alpha)
**Status**: Actively developed
**Last Updated**: 2026-12-07
