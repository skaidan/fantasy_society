# Enclave Lore Builder - Quick Start Guide

## 🚀 Getting Started (30 seconds)

### Option 1: Full Automatic Build & Export

```bash
cd /workspaces/fantasy_society
python3 build_enclave_lore.py
```

**Output:**
- `enclave_lore/enclave_lore.json` - Structured data for your world
- `enclave_lore/enclave_lore.md` - Readable markdown document

## 🎯 Common Tasks

### Search for Places

```bash
# Find all inns
python3 enclave_lore_cli.py search inn

# Find all temples/shrines
python3 enclave_lore_cli.py search temple
```

### View Place Details

```bash
# Get full details about the Blacksmith
python3 enclave_lore_cli.py details Blacksmith

# Get information about an Inn
python3 enclave_lore_cli.py details Inn
```

### Filter by Type

```bash
# List all shops
python3 enclave_lore_cli.py filter shop

# List all services (inns, stables, healers, etc.)
python3 enclave_lore_cli.py filter service

# List all religious locations
python3 enclave_lore_cli.py filter worship
```

### Export Specific Categories

```bash
# Export only shops to a file
python3 enclave_lore_cli.py export-type shop my_shops.json

# Export only services
python3 enclave_lore_cli.py export-type service services.json
```

### View All Places

```bash
# Text format (organized by type)
python3 enclave_lore_cli.py list

# JSON format
python3 enclave_lore_cli.py list json
```

### View Statistics

```bash
python3 enclave_lore_cli.py stats
```

## 📊 What You Get

The script extracts **120 unique places** from your source documents:

| Category | Count | Examples |
|----------|-------|----------|
| Locations | 97 | Almacén, Altar, Anfiteatro, Puerta |
| Shops | 13 | Blacksmith, Baker, Jeweler, Mage |
| Services | 7 | Inn, Stables, Healer, Guide |
| Worship | 3 | Temple, Shrine, Altar |

## 📄 Files Overview

### Source Files
- `ENCLAVE_ANALYSIS.md` - Analysis of enclave generation system with place tables
- `enclaves/enclaves.md` - Official Spanish enclave guide with pregenerated locations

### Generated Files
```
enclave_lore/
├── enclave_lore.json       ← Programmatic access to all lore
└── enclave_lore.md         ← Human-readable documentation
```

### Script Files
- `build_enclave_lore.py` - Core lore generation engine
- `enclave_lore_cli.py` - User-friendly command-line interface
- `ENCLAVE_LORE_BUILDER.md` - Full technical documentation

## 🎲 Generated Lore Examples

### Blacksmith (Shop)
> "The Blacksmith stands as a testament to craftsmanship and trade. Stories echo within its walls of deals struck and fortunes made. Its essence is tied to Shops, Commercial, Trade."

### Temple (Worship)
> "Sacred ground, the Temple has been a place of faith and contemplation for generations. Its essence is tied to Religion, Culture, Community."

### Inn (Service)
> "The Inn operates as a nexus of activity, where stories intersect and fortunes are determined. Its essence is tied to Services, Essential, Commerce."

## 💡 Tips for World Building

1. **Use in Campaign Prep**
   ```bash
   python3 enclave_lore_cli.py export
   # Read enclave_lore.md during session planning
   ```

2. **Create NPC Hooks**
   ```bash
   python3 enclave_lore_cli.py details "Blacksmith"
   # Use lore to create NPC connections
   ```

3. **Build Encounter Locations**
   ```bash
   python3 enclave_lore_cli.py filter shop
   # Place encounters at these merchants
   ```

4. **Export for Sharing**
   ```bash
   python3 enclave_lore_cli.py export-type shop group_shops.json
   # Share merchant list with players
   ```

## ⚙️ Advanced Usage

### Custom Lore Build (Python Script)

```python
from build_enclave_lore import EnclaveLorelibrary

# Create library
lib = EnclaveLorelibrary(
    "ENCLAVE_ANALYSIS.md",
    "enclaves/enclaves.md"
)

# Build lore
places = lib.build()

# Access places programmatically
for place in places:
    print(f"{place.name}: {place.lore}")

# Export to your format
lib.export_json("my_lore.json")
```

### Filter and Process Results

```python
from build_enclave_lore import PlaceType

# Get only shops
shops = [p for p in places if p.place_type == PlaceType.SHOP]

# Get places with specific characteristics
trade_places = [p for p in places 
                if "Trade" in p.related_characteristics]
```

## 🐛 Troubleshooting

**Q: Script doesn't find the files**
- Ensure you're running from `/workspaces/fantasy_society`
- Check that `ENCLAVE_ANALYSIS.md` exists
- Check that `enclaves/enclaves.md` exists

**Q: No places extracted**
- Run with verbose mode: `python3 build_enclave_lore.py`
- Check file encoding (should be UTF-8)
- Verify source files aren't corrupted

**Q: Want to modify extraction logic**
- Edit `build_enclave_lore.py` in the extractor classes
- Look for `extract_places_from_analysis()` method
- Modify regex patterns to match your needs

**Q: Output looks incomplete**
- Run build again, previous runs may be cached
- Check `enclave_lore/enclave_lore.md` for full output
- Use `--list json` for structured view

## 📚 Next Steps

1. **Build the lore:**
   ```bash
   python3 build_enclave_lore.py
   ```

2. **Review the output:**
   - Open `enclave_lore/enclave_lore.md` in your editor
   - Browse through organized places

3. **Use in your campaign:**
   - Search for specific location types
   - Export filtered results
   - Create custom additions

4. **Integrate with City Generation:**
   - Use place lore when generating medieval cities
   - Connect enclave places to city districts
   - Create NPC connections to places

## 📞 Support

For detailed technical information, see:
- [ENCLAVE_LORE_BUILDER.md](ENCLAVE_LORE_BUILDER.md) - Full documentation
- [ENCLAVE_ANALYSIS.md](ENCLAVE_ANALYSIS.md) - Enclave generation tables
- [enclaves/enclaves.md](enclaves/enclaves.md) - Original guide

---

**Ready to build?** Start with:
```bash
python3 build_enclave_lore.py
```

Generated lore will be in `enclave_lore/` directory! 🎲✨
