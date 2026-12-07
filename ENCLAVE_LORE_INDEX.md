# Enclave Lore Builder - Complete Index

## 📚 Documentation Guide

Start here and navigate based on your needs:

### 🏃 I Want to Get Started Quickly (5 minutes)
→ **[ENCLAVE_LORE_QUICKSTART.md](ENCLAVE_LORE_QUICKSTART.md)**
- Instant setup
- Common commands
- Quick examples
- Tips for world building

### 📖 I Want a Complete Overview (10 minutes)
→ **[ENCLAVE_LORE_README.md](ENCLAVE_LORE_README.md)**
- What it does
- Features breakdown
- Architecture overview
- Use cases
- Performance specs

### 🔧 I Want Technical Details (20 minutes)
→ **[ENCLAVE_LORE_BUILDER.md](ENCLAVE_LORE_BUILDER.md)**
- Full architecture
- Class structure
- Data formats
- Customization guide
- Integration points

### 📦 I Want the Delivery Summary
→ **[ENCLAVE_LORE_DELIVERY.md](ENCLAVE_LORE_DELIVERY.md)**
- What was delivered
- File organization
- Verification checklist
- Learning path

### 💻 I Want to See Examples
→ **[enclave_lore_examples.py](enclave_lore_examples.py)**
- 10 working examples
- Usage patterns
- Filter/search demos
- Export demonstrations
- Programmatic access

---

## 🐍 Script Reference

### Main Engine
**[build_enclave_lore.py](build_enclave_lore.py)**
- Standalone executable
- No external dependencies
- Runs in ~2 seconds
- Creates: enclave_lore.json + enclave_lore.md

```bash
python3 build_enclave_lore.py
```

### CLI Wrapper
**[enclave_lore_cli.py](enclave_lore_cli.py)**
- 10+ commands for place management
- Search, filter, details
- Export and statistics
- Help system included

```bash
python3 enclave_lore_cli.py help
python3 enclave_lore_cli.py search blacksmith
python3 enclave_lore_cli.py filter shop
```

### Examples & Demos
**[enclave_lore_examples.py](enclave_lore_examples.py)**
- 10 complete working examples
- Shows all major features
- Demonstrates API usage
- Generates sample outputs

```bash
python3 enclave_lore_examples.py
```

---

## 📂 Generated Output

Located in `enclave_lore/` directory:

### JSON Data Format
**[enclave_lore.json](enclave_lore/enclave_lore.json)**
- 120 unique places
- Structured data format
- Full metadata included
- Ready for programmatic access
- 50 KB file

### Markdown Documentation  
**[enclave_lore.md](enclave_lore/enclave_lore.md)**
- 120 places formatted for reading
- Organized by place type
- Lore formatted nicely
- Print-friendly
- 40 KB file

### Filtered Exports
**[shops_only.json](enclave_lore/shops_only.json)** (4.9 KB)
- 13 shops only
- Demonstration of filtering

**[services_guide.md](enclave_lore/services_guide.md)** (1.3 KB)
- Services organized for players
- Example player-friendly output

---

## 📊 Data Summary

### Extracted Places: 120 Total

| Type | Count | Examples |
|------|-------|----------|
| Locations | 97 | Almacén, Altar, Anfiteatro, Puerta |
| Shops | 13 | Blacksmith, Baker, Jeweler, Mage |
| Services | 7 | Inn, Stables, Healer, Guide |
| Worship | 3 | Temple, Shrine, Cult location |

### Source Documents

- **ENCLAVE_ANALYSIS.md** - 23 places from tables
- **enclaves/enclaves.md** - 160 places from Spanish guide
- **Total extraction**: 183 → deduplicated to 120

---

## 🎯 Quick Command Reference

### Build & Export
```bash
python3 build_enclave_lore.py                    # Full build
python3 enclave_lore_cli.py build --verbose      # With progress
python3 enclave_lore_cli.py export               # Export all formats
```

### Search & Filter
```bash
python3 enclave_lore_cli.py search blacksmith    # Find by name
python3 enclave_lore_cli.py search inn           # Partial match
python3 enclave_lore_cli.py filter shop          # By type
python3 enclave_lore_cli.py filter service       # Services only
```

### View Details
```bash
python3 enclave_lore_cli.py list                 # Text format
python3 enclave_lore_cli.py list json            # JSON format
python3 enclave_lore_cli.py details Blacksmith   # Full details
python3 enclave_lore_cli.py stats                # Statistics
```

### Export Filtered
```bash
python3 enclave_lore_cli.py export-type shop shops.json
python3 enclave_lore_cli.py export-type service services.json
```

---

## 🚀 Getting Started (Step by Step)

### Step 1: Understand the System
Read: **ENCLAVE_LORE_README.md** (~10 min)

### Step 2: Quick Start
Follow: **ENCLAVE_LORE_QUICKSTART.md** (~5 min)

### Step 3: Run It
```bash
cd /workspaces/fantasy_society
python3 build_enclave_lore.py
```

### Step 4: Explore Results
```bash
python3 enclave_lore_cli.py list
python3 enclave_lore_cli.py search inn
python3 enclave_lore_cli.py filter shop
```

### Step 5: Review Documentation
- Read the generated enclave_lore.md file
- Review enclave_lore.json for structured access
- Look at enclave_lore_examples.py for usage patterns

### Step 6: Customize
- Edit build_enclave_lore.py to add custom templates
- Modify extractors for new place types
- Create new export formats

---

## 📋 Source Documents

### ENCLAVE_ANALYSIS.md
- **Purpose**: Analysis of enclave generation system
- **Size**: ~12 KB
- **Content**: Settlement generation tables and processes
- **Places extracted**: 23 (shops, services, worship)

### enclaves/enclaves.md
- **Purpose**: Official Spanish enclave generation guide
- **Size**: ~3.3 MB (45,000 lines)
- **Content**: Complete enclave generator with examples
- **Places extracted**: 160 pregenerated locations

---

## ✨ Feature Overview

### Extraction Features
- ✓ Automatic place identification
- ✓ Multi-language support (English, Spanish)
- ✓ Pattern-based extraction
- ✓ Duplicate detection and removal

### Lore Generation Features
- ✓ Template-based narratives
- ✓ Type-specific variations
- ✓ Characteristic integration
- ✓ Customizable templates

### Export Features
- ✓ JSON format (programmatic)
- ✓ Markdown format (human-readable)
- ✓ Filtered exports
- ✓ Custom format support

### Search & Access Features
- ✓ Full-text search
- ✓ Type-based filtering
- ✓ Detailed place information
- ✓ Statistics reporting

### Integration Features
- ✓ Python library mode
- ✓ CLI mode
- ✓ Programmatic access
- ✓ Extensible architecture

---

## 🎓 Usage Scenarios

### For Game Masters
1. Build lore: `python3 build_enclave_lore.py`
2. Search for location: `python3 enclave_lore_cli.py search blacksmith`
3. Get details: `python3 enclave_lore_cli.py details Blacksmith`
4. Use in campaign prep with enclave_lore.md

### For World Builders
1. Run examples: `python3 enclave_lore_examples.py`
2. Create custom export: `python3 enclave_lore_cli.py export-type shop shops.json`
3. Use programmatically in your code
4. Extend with custom extractors

### For Developers
1. Import as library: `from build_enclave_lore import *`
2. Create custom extractors
3. Add new place types
4. Extend export formats
5. Integrate with other systems

### For Content Creators
1. Export all data: `python3 enclave_lore_cli.py export`
2. Convert to your format
3. Create player guides
4. Document your world
5. Share with community

---

## 🔗 Integration Points

Connect with other systems:
- Medieval Fantasy City Generator
- NPC generation systems
- Quest/encounter hooks
- Enclave settlement builders
- Campaign management tools

---

## 📞 Support & Help

| Need | Resource |
|------|----------|
| Quick start | ENCLAVE_LORE_QUICKSTART.md |
| Overview | ENCLAVE_LORE_README.md |
| Technical details | ENCLAVE_LORE_BUILDER.md |
| Delivery info | ENCLAVE_LORE_DELIVERY.md |
| Working examples | enclave_lore_examples.py |
| CLI help | `python3 enclave_lore_cli.py help` |

---

## 📝 Version Information

- **Version**: 1.0
- **Status**: Stable - Production Ready
- **Created**: 2026-12-07
- **Last Updated**: 2026-12-07
- **Python**: 3.7+
- **Dependencies**: None (stdlib only)

---

## 🎲 Ready to Build?

```bash
cd /workspaces/fantasy_society
python3 build_enclave_lore.py
```

Your enclave lore awaits! ✨

---

**Navigation Guide Created** ✓
Start with this document to find the resource you need!
