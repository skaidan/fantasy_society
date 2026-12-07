# 🚀 Quick Start - Full Information CLI

## One Command to See Everything

```bash
python3 enclave_full_info.py FORTIFICATION 6578
```

## What You Get

A **complete, detailed report** showing:

✅ Settlement name, type, seed
✅ Location, size, age
✅ Specialty and visitor flow
✅ Leadership and community details
✅ Attitude, crime rate, wealth
✅ ALL shops and services (with names)
✅ ALL worship places
✅ Military features (for fortifications)
✅ Full narrative/lore story

---

## 📋 More Examples

```bash
# Village with seed 1234
python3 enclave_full_info.py VILLAGE 1234

# City with seed 9999
python3 enclave_full_info.py CITY 9999

# Capital with seed 777
python3 enclave_full_info.py CAPITAL 777

# Random settlement with random seed
python3 enclave_full_info.py

# Using flags instead of positional args
python3 enclave_full_info.py --type VILLA --seed 555
python3 enclave_full_info.py -t FORT -s 6578
```

---

## 🎯 Settlement Types

All these work:
- `FORTIFICATION` / `FORT`
- `VILLAGE` / `PUEBLO`
- `VILLA`
- `CITY` / `CIUDAD`
- `CAPITAL`
- `TRADING_POST` / `TRADING` / `POST`

---

## 💡 Why This Is Better

| Feature | Before | After |
|---------|--------|-------|
| Fields shown | 11 | 30+ |
| Shops listed | Count only | All listed |
| Services listed | Count only | All listed |
| Military info | None | Complete |
| Lore | None | Full narrative |
| Reproducibility | Poor | Perfect (seed) |

---

## ✨ Sample Output

```
==========================================================================================
                                  SETTLEMENT: Fort #648                                   
==========================================================================================

📍 BASIC INFORMATION
  Type:              FORTIFICATION
  Seed:              6578
  Location:          Plains Fort
  Size:              Small
  Age:               Recent

📋 PASO 1: BASIC DETAILS
  Specialty:         Trade checkpoint
  Visitor Flow:      High - Open to merchants/officials
  Condition:         Excellent
  Fortification Type: Fortress

👥 PASO 2: COMMUNITY CHARACTERISTICS
  Population:        Military - Disciplined
  Leadership:        Military Commander
  Attitude:          Tense
  Crime Rate:        Moderate - Some petty crime
  Wealth:            Poor - Basic supplies only

🎖️  MILITARY INFORMATION
  Garrison Size:     Large
  Soldiers:          175
  Purpose:           Resource Protection
  Morale:            Fair

🏢 PASO 3: ESTABLISHMENTS
  Shops (1):
    • Herbalist
  Services (5):
    • Quartermaster, Tavern, Healer, Armorer, Blacksmith
  Worship Places (2):
    • Chapel, Shrine
  Military Features (7):
    • Barracks, Armory, Training Grounds, Watchtowers, Walls, Gates, Stables
  Support Features (4):
    • Chapel, Infirmary, Kitchen, Command Center

📖 NARRATIVE (LORE)
  Fort #648: Newly constructed modest stronghold
  LOCATION: Plains Fort
  This newly constructed fortress defends valuable regional resources...
  [Full narrative provided]
```

---

## 🎉 That's It!

Simple command, complete information.

```bash
python3 enclave_full_info.py FORTIFICATION 6578
```

