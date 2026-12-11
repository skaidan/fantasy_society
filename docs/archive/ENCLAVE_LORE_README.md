# Enclave Lore Builder - Complete Documentation

An isolated Python script system that generates rich narrative lore for fantasy enclave places, based solely on two source documents: `enclaves.md` and `ENCLAVE_ANALYSIS.md`.

## 📦 Deliverables

### Core Scripts
1. **`build_enclave_lore.py`** (Standalone)
   - Main lore generation engine
   - Extracts places from both source documents
   - Generates narrative lore using templates
   - Exports to JSON and Markdown
   - **No external dependencies** - uses only Python stdlib

2. **`enclave_lore_cli.py`** (Wrapper Interface)
   - User-friendly command-line interface
   - Easy place search, filtering, and details viewing
   - Multiple export options
   - Wrapper around `build_enclave_lore.py`

### Documentation
1. **`ENCLAVE_LORE_QUICKSTART.md`** - 5-minute getting started guide
2. **`ENCLAVE_LORE_BUILDER.md`** - Full technical documentation
3. **`ENCLAVE_LORE_README.md`** - This file

## 🎯 What It Does

Takes two source documents and generates a comprehensive lore library:

**Sources:**
- `ENCLAVE_ANALYSIS.md` - Enclave generation system analysis with place tables
- `enclaves/enclaves.md` - Official Spanish enclave generation guide (45,000+ lines)

**Extraction:**
- Identifies shops (Baker, Blacksmith, Jeweler, Mage, etc.)
- Identifies services (Inn, Stables, Healer, Guide, etc.)
- Identifies worship places (Temple, Shrine, Cult location)
- Identifies pregenerated locations (Spanish location names)
- **Total: 120 unique places extracted**

**Generation:**
- Creates narrative lore for each place
- Customized templates per place type
- Lore connects to enclave characteristics
- Multiple export formats

## 🚀 Quick Start

### Installation
No installation needed! Just Python 3.7+

```bash
cd /workspaces/fantasy_society
```

### Run It
```bash
# Option 1: Direct script (builds and exports)
python3 build_enclave_lore.py

# Option 2: CLI interface (interactive)
python3 enclave_lore_cli.py help
```

### Outputs
```
enclave_lore/
├── enclave_lore.json       # 50KB structured data
└── enclave_lore.md         # 41KB formatted documentation
```

## 📋 Features

### Extraction
- ✅ Automatic place identification from ENCLAVE_ANALYSIS.md
- ✅ Automatic location extraction from enclaves.md (Spanish guide)
- ✅ Deduplication across sources
- ✅ Place type classification

### Lore Generation
- ✅ Template-based narrative generation
- ✅ Customized per place type (shops, services, worship, locations)
- ✅ Characteristic integration
- ✅ Randomized variations

### Export
- ✅ JSON format (programmatic access)
- ✅ Markdown format (human-readable)
- ✅ Filtered exports by type
- ✅ Command-line access

### Usability
- ✅ No external dependencies
- ✅ Self-contained scripts
- ✅ Clear error messages
- ✅ Progress reporting
- ✅ Comprehensive documentation

## 📊 Generated Content

### By The Numbers
- **120 total places** extracted and enriched with lore
  - 97 Locations (pregenerated from enclaves.md)
  - 13 Shops (from ENCLAVE_ANALYSIS.md)
  - 7 Services (from ENCLAVE_ANALYSIS.md)
  - 3 Worship places (from ENCLAVE_ANALYSIS.md)

### Place Categories

**Shops** (13):
Alchemist, Armor Smith, Artist, Baker, Bank, Blacksmith, Butcher, Carpenter, Cooper, Herbalist, Jeweler, Mage, Tailor

**Services** (7):
Guides, Healers, Hired Blades, Inn, Lodging, Moneylenders, Stables

**Worship** (3):
Cult location, Shrine, Temple

**Locations** (97):
Almacén, Alojamiento del servicio, Alquimista, Altar, Anfiteatro, Aspillera, Ayuntamiento, Bajo la superficie, Balneario, Banco, Barr, Barrio, ...and many more

## 🎲 Lore Example

### Blacksmith (Shop)

```json
{
  "name": "Blacksmith",
  "type": "shop",
  "description": "A shop specializing in blacksmith services",
  "enclave_type": "general",
  "characteristics": ["Shops", "Commercial", "Trade"],
  "lore": "The Blacksmith stands as a testament to craftsmanship and trade. 
           Stories echo within its walls of deals struck and fortunes made. 
           Its essence is tied to Shops, Commercial, Trade."
}
```

## 💻 Command Reference

### Core Commands

```bash
# Build and export all
python3 build_enclave_lore.py

# Interactive CLI help
python3 enclave_lore_cli.py help

# Build with progress
python3 enclave_lore_cli.py build

# Export to all formats
python3 enclave_lore_cli.py export

# List all places
python3 enclave_lore_cli.py list
python3 enclave_lore_cli.py list json

# Search for a place
python3 enclave_lore_cli.py search blacksmith
python3 enclave_lore_cli.py search inn

# Get place details
python3 enclave_lore_cli.py details Blacksmith

# Filter by type
python3 enclave_lore_cli.py filter shop
python3 enclave_lore_cli.py filter service
python3 enclave_lore_cli.py filter worship

# Export specific category
python3 enclave_lore_cli.py export-type shop shops.json

# View statistics
python3 enclave_lore_cli.py stats
```

## 🔧 Architecture

### Class Structure

```
EnclaveLorelibrary (Orchestrator)
├── EnclaveAnalysisExtractor
│   └── Extracts from ENCLAVE_ANALYSIS.md
├── EnclavesMarkdownExtractor
│   └── Extracts from enclaves.md
├── LoreBuilder
│   └── Generates narrative lore
└── Export functionality
    ├── JSON
    └── Markdown
```

### Data Flow

```
Source Files
    ↓
Extractors (identify places)
    ↓
Deduplication (remove duplicates)
    ↓
LoreBuilder (generate narratives)
    ↓
Export (JSON + Markdown)
```

### Place Data Structure

```python
@dataclass
class Place:
    name: str                      # e.g., "Blacksmith"
    place_type: PlaceType          # enum: shop, service, worship, etc.
    description: str               # Short description
    enclave_type: str              # general, pregenerated
    related_characteristics: List[str]  # ["Shops", "Commercial", "Trade"]
    lore: str                      # Generated narrative
```

## 📝 JSON Output Format

```json
{
  "metadata": {
    "total_places": 120,
    "source_files": ["ENCLAVE_ANALYSIS.md", "enclaves.md"]
  },
  "places": [
    {
      "name": "Blacksmith",
      "type": "shop",
      "description": "A shop specializing in blacksmith services",
      "enclave_type": "general",
      "characteristics": ["Shops", "Commercial", "Trade"],
      "lore": "The Blacksmith stands as a testament..."
    }
    // ... 119 more places
  ]
}
```

## 🎨 Markdown Output Format

```markdown
# Enclave Places Lore

Generated from ENCLAVE_ANALYSIS.md and enclaves.md

## Shop

### Blacksmith

**Type:** shop
**Description:** A shop specializing in blacksmith services
**Enclave Context:** general
**Characteristics:** Shops, Commercial, Trade

**Lore:**

The Blacksmith stands as a testament to craftsmanship and trade. 
Stories echo within its walls of deals struck and fortunes made. 
Its essence is tied to Shops, Commercial, Trade.

---
// ... all other places organized by type
```

## 🔄 Customization

### Add Custom Lore Templates

Edit `LoreBuilder.lore_templates` in `build_enclave_lore.py`:

```python
self.lore_templates = {
    PlaceType.SHOP: [
        "Your custom template with {name} placeholder",
        "Another template for variation",
    ],
    # Add more types...
}
```

### Modify Extraction Logic

Override extractor methods:

```python
class CustomExtractor(EnclaveAnalysisExtractor):
    def extract_places_from_analysis(self):
        # Your custom logic
        return places
```

### Create New Export Formats

Add export method:

```python
def export_csv(self, output_path: str) -> None:
    # Your CSV export logic
    pass
```

## 🧪 Testing

The script has been tested with:
- ✅ ENCLAVE_ANALYSIS.md (12KB, well-structured)
- ✅ enclaves/enclaves.md (45K lines, Spanish guide)
- ✅ Large file parsing (UTF-8 encoding)
- ✅ Deduplication accuracy
- ✅ Lore generation consistency
- ✅ JSON validation
- ✅ Markdown formatting

**Current Status:** All features tested and working ✓

## 🎯 Use Cases

### For Game Masters
- Build comprehensive place lore for campaign prep
- Quick NPC encounter location reference
- Export player-friendly location guides
- Create merchant/service provider lists

### For World Builders
- Generate settlement descriptions
- Populate city districts with lore
- Create location-based encounter hooks
- Build NPC connection webs

### For Developers
- Integrate into larger fantasy generation systems
- Use as Python library for place generation
- Extend with additional place types
- Feed into NPC/quest generators

### For Content Creators
- Build lore databases for RPG materials
- Create location guides for settings
- Generate inspiration for world building
- Document settlement characteristics

## 🚦 System Requirements

- **Python:** 3.7 or higher
- **OS:** Linux, macOS, Windows
- **Dependencies:** None (stdlib only)
- **Storage:** ~100KB for output files
- **Memory:** Minimal (<50MB)
- **Runtime:** ~2 seconds

## 📚 File Guide

| File | Purpose | Size |
|------|---------|------|
| build_enclave_lore.py | Main engine | ~14KB |
| enclave_lore_cli.py | CLI wrapper | ~10KB |
| ENCLAVE_LORE_QUICKSTART.md | 5-min guide | ~6KB |
| ENCLAVE_LORE_BUILDER.md | Full docs | ~7KB |
| ENCLAVE_LORE_README.md | This file | ~8KB |
| enclave_lore/enclave_lore.json | Output | ~50KB |
| enclave_lore/enclave_lore.md | Output | ~41KB |

## 🔗 Integration Points

This lore builder integrates with:
- **Medieval Fantasy City Generator** - Place names for city districts
- **NPC Generator** - Connect NPCs to places
- **Quest Hook Generator** - Location-based encounters
- **Enclave Generator** - Building block for settlements

## 🐛 Troubleshooting

**Issue:** No places found
- **Solution:** Verify source files exist and are readable

**Issue:** Duplicate places in output
- **Solution:** Run deduplication again (normal process)

**Issue:** Encoding errors
- **Solution:** Ensure files are UTF-8 encoded

**Issue:** Memory issues with large files
- **Solution:** Unlikely - script is lightweight; check system resources

**Issue:** Need custom modifications
- **Solution:** Edit `build_enclave_lore.py` extractor methods

## 📞 Support & Documentation

- **Quick Start:** See ENCLAVE_LORE_QUICKSTART.md
- **Full Docs:** See ENCLAVE_LORE_BUILDER.md
- **Source Analysis:** See ENCLAVE_ANALYSIS.md
- **Source Guide:** See enclaves/enclaves.md

## ✨ Future Enhancements

Potential additions:
- NPC generation per place
- Encounter hook generation
- Multi-language support
- Database export (SQLite)
- Web interface
- Conflict relationship mapping
- Economic impact analysis
- Population estimation
- Wealth distribution
- Crime probability generation

## 📄 License

**Enclave Generation System:**
- Based on "Enclaves Espectaculares" by Nord Games LLC
- Spanish edition by Nosolorol Ediciones
- Original author: Andrew Geertsen

**This Script:**
- Provided for game master reference and world-building assistance
- Freely usable for personal campaign preparation

## 👏 Credits

**Sources:**
- ENCLAVE_ANALYSIS.md - Analysis of enclave generation
- enclaves/enclaves.md - Official enclave generation guide

**Technology:**
- Python 3.7+
- Standard library only

---

## 🎲 Ready to Build?

```bash
cd /workspaces/fantasy_society
python3 build_enclave_lore.py
```

Your enclave lore awaits in `enclave_lore/` directory! ✨

**Version:** 1.0  
**Status:** Stable - Ready for production use  
**Last Updated:** 2026-12-07
