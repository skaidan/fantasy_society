# Enhanced CLI - Full Information Display

## 🚀 Overview

The CLI has been enhanced to display **ALL available information** about generated settlements, including:

- Basic information (name, type, seed, location, size, age)
- Specialized details (specialty, visitor flow, condition)
- Community characteristics (demographics, leadership, morale, attitude)
- Military information (for Fortifications)
- Complete establishment listings (shops, services, worship places)
- Narrative/Lore

---

## 📝 Usage

### Option 1: Direct Python Script (RECOMMENDED)

**Command:**
```bash
python3 enclave_full_info.py [SETTLEMENT_TYPE] [SEED]
```

**Examples:**

```bash
# Fortification with seed 6578
python3 enclave_full_info.py FORTIFICATION 6578

# City with seed 1234
python3 enclave_full_info.py CITY 1234

# Village with seed 9999
python3 enclave_full_info.py VILLAGE 9999

# Capital with custom seed
python3 enclave_full_info.py --type CAPITAL --seed 777

# Random settlement with random seed
python3 enclave_full_info.py
```

### Settlement Type Aliases

All these work:
- `FORTIFICATION` or `FORT`
- `VILLAGE` or `PUEBLO`
- `VILLA`
- `CITY` or `CIUDAD`
- `CAPITAL`
- `TRADING_POST`, `TRADING`, or `POST`

---

## 📊 Output Example

### Command
```bash
python3 enclave_full_info.py FORTIFICATION 6578
```

### Output

```
==========================================================================================
                                  SETTLEMENT: Fort #648                                   
==========================================================================================

📍 BASIC INFORMATION
------------------------------------------------------------------------------------------
  Type:              FORTIFICATION
  Seed:              6578
  Location:          Plains Fort
  Size:              Small
  Age:               Recent

📋 PASO 1: BASIC DETAILS
------------------------------------------------------------------------------------------
  Specialty:         Trade checkpoint
  Visitor Flow:      High - Open to merchants/officials
  Condition:         Excellent
  Fortification Type: Fortress

👥 PASO 2: COMMUNITY CHARACTERISTICS
------------------------------------------------------------------------------------------
  Population:        Military - Disciplined
  Leadership:        Military Commander
  Attitude:          Tense
  Crime Rate:        Moderate - Some petty crime
  Wealth:            Poor - Basic supplies only

🎖️  MILITARY INFORMATION
------------------------------------------------------------------------------------------
  Garrison Size:     Large
  Soldiers:          175
  Purpose:           Resource Protection
  Morale:            Fair

🏢 PASO 3: ESTABLISHMENTS
------------------------------------------------------------------------------------------
  Shops (1):
    • Herbalist

  Services (5):
    • Quartermaster
    • Tavern
    • Healer
    • Armorer
    • Blacksmith

  Worship Places (2):
    • Chapel
    • Shrine

  Military Features (7):
    • Barracks
    • Armory
    • Training Grounds
    • Watchtowers
    • Walls
    • Gates
    • Stables

  Support Features (4):
    • Chapel
    • Infirmary
    • Kitchen
    • Command Center

📖 NARRATIVE (LORE)
------------------------------------------------------------------------------------------
Fort #648: Newly constructed modest stronghold

LOCATION: Plains Fort

This newly constructed fortress defends valuable regional resources. The garrison of 175 
soldiers maintains order and security under the command of a military commander.

STRUCTURAL STATUS:
The fortification is in excellent condition with recent repairs. Currently, morale is 
acceptable among the stationed forces.

TACTICAL POSITION:
Relations are strained and difficult

MILITARY INFRASTRUCTURE:
Key facilities include Barracks, Armory, Training Grounds for defensive operations, 
supplemented by Chapel, Infirmary, Kitchen, Command Center for garrison support.

SERVICES & AMENITIES:
The garrison sustains itself through Quartermaster, Tavern, Healer, Armorer, Blacksmith 
and Herbalist for essential needs. A chapel provides spiritual comfort to those stationed here.

OVERVIEW:
This fortress represents an important military installation, maintaining manageable circumstances.

==========================================================================================
```

---

## 🎯 Information Categories

### 📍 Basic Information
- Settlement name
- Settlement type
- Generation seed
- Location
- Size
- Age

### 📋 Paso 1: Basic Details
Type-specific information:
- **All types**: Specialty, Visitor Flow
- **Fortifications**: Condition, Fortification Type
- **Villages**: Condition

### 👥 Paso 2: Community Characteristics
- Demographics (cultural composition)
- Population density
- Leadership type
- Law enforcement
- Attitude toward visitors
- Crime rate
- Wealth level
- **Fortifications only**: Population density (Military - Disciplined), Morale

### 🎖️ Military Information
*Fortifications only*:
- Garrison size category
- Number of soldiers
- Military purpose
- Troop morale

### 🏢 Paso 3: Establishments
Categorized by type:
- **Shops**: Merchants and traders
- **Services**: Inns, healers, stables, etc.
- **Worship Places**: Temples, shrines, altars
- **Military Features** *(Fortifications)*: Defensive structures
- **Support Features** *(Fortifications)*: Garrison support buildings

### 📖 Narrative (Lore)
Rich, contextual storytelling that describes the settlement in narrative form, including:
- Current state and purpose
- History and background
- Key facilities
- Community character
- Challenges and opportunities

---

## 🔄 Reproducibility

Use the same seed to generate identical settlements:

```bash
# Generate Fort #648
python3 enclave_full_info.py FORTIFICATION 6578

# Generate same Fort #648 again
python3 enclave_full_info.py FORTIFICATION 6578

# Output will be identical both times
```

---

## 🔧 Technical Details

### File: `enclave_full_info.py`

**Location**: `/workspaces/fantasy_society/enclave_full_info.py`

**Features**:
- Command-line argument parsing
- Multiple settlement type aliases
- Full information display using enhanced CLI
- Seed handling (integers, random)
- Help text: `python3 enclave_full_info.py --help`

### Modified Files

**`enclave_autobuild_cli.py`**
- Enhanced `display_settlement_summary()` method
- Now shows ALL available settlement data
- Type-specific field detection using `hasattr()`
- Organized by information categories with emoji headers
- Includes complete narrative/lore display

---

## 📋 Comparison: Before vs After

### BEFORE (Limited)
```
Settlement: Fort #648
Type: FORTIFICATION
Location: Plains Fort
Size: Small
Age: Recent
Specialty: Trade checkpoint
Visitor Flow: High - Open to merchants/officials
Attitude: Tense
Crime Rate: Moderate - Some petty crime
Wealth: Poor - Basic supplies only
Shops: 1 | Services: 5 | Worship: 2
```

### AFTER (Complete)
```
Settlement: Fort #648
Type: FORTIFICATION
Seed: 6578
Location: Plains Fort
Size: Small
Age: Recent
Specialty: Trade checkpoint
Visitor Flow: High - Open to merchants/officials
Condition: Excellent
Fortification Type: Fortress

Population: Military - Disciplined
Leadership: Military Commander
Attitude: Tense
Crime Rate: Moderate - Some petty crime
Wealth: Poor - Basic supplies only

Garrison Size: Large
Soldiers: 175
Purpose: Resource Protection
Morale: Fair

Shops (1): Herbalist
Services (5): Quartermaster, Tavern, Healer, Armorer, Blacksmith
Worship Places (2): Chapel, Shrine
Military Features (7): [all 7 listed]
Support Features (4): [all 4 listed]

NARRATIVE: [Full lore provided]
```

---

## ✨ Key Improvements

✅ **100% Data Exposure**: All fields displayed
✅ **Organized Format**: Grouped by logical categories
✅ **Type-Specific Info**: Fortifications show military details
✅ **Complete Listings**: All shops, services, facilities listed
✅ **Narrative Integration**: Lore automatically displayed
✅ **Easy Command-Line**: Simple syntax for quick generation
✅ **Reproducible**: Same seed = same results

---

## 🚀 Quick Start

```bash
# Generate Fortification with seed 6578 and see ALL info
python3 enclave_full_info.py FORTIFICATION 6578
```

That's it! 🎉
