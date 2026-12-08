# Enclave Lore Builder

A Python script that generates narrative lore from places and locations in fantasy enclaves based on two source documents:
- **ENCLAVE_ANALYSIS.md** - Analysis of enclave generation systems
- **enclaves/enclaves.md** - Comprehensive enclave generation guide with pregenerated examples

## Overview

The Enclave Lore Builder creates rich narrative descriptions for every place found in enclaves, categorizing them by type and providing contextualized lore that connects them to the broader enclave ecosystem.

## Features

✨ **Automatic Place Extraction**
- Extracts shops, services, and worship places from ENCLAVE_ANALYSIS.md
- Extracts pregenerated locations from enclaves.md (Spanish guide)
- Deduplicates places across sources

📖 **Narrative Lore Generation**
- Generates context-aware lore for each place
- Customized templates per place type
- Lore connects places to enclave characteristics

🔄 **Multiple Export Formats**
- JSON format for programmatic access
- Markdown format for human-readable documentation
- Organized by place type for easy browsing

📊 **Place Categorization**
- Shop (merchants, craftspeople, traders)
- Service (inns, stables, healers, guides)
- Worship (temples, shrines, religious sites)
- Location (landmarks, districts, landmarks)

## Installation & Usage

### Requirements
- Python 3.7+
- No external dependencies required (uses only standard library)

### Running the Script

```bash
cd /workspaces/fantasy_society
python3 build_enclave_lore.py
```

### Output

The script creates an `enclave_lore/` directory containing:

1. **enclave_lore.json** - Structured data with metadata and lore
2. **enclave_lore.md** - Formatted markdown document organized by place type

### Output Format

#### JSON Structure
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
      "lore": "Blacksmith has long been a cornerstone of commerce..."
    }
  ]
}
```

#### Markdown Structure
```markdown
## Shop

### Blacksmith

**Type:** shop
**Description:** A shop specializing in blacksmith services
**Enclave Context:** general
**Characteristics:** Shops, Commercial, Trade

**Lore:**

Blacksmith has long been a cornerstone of commerce in the enclave...
```

## Architecture

### Main Classes

**EnclaveAnalysisExtractor**
- Parses ENCLAVE_ANALYSIS.md
- Extracts shops, services, and worship places from PASO 3 tables
- Associates characteristics with each place

**EnclavesMarkdownExtractor**
- Parses enclaves.md (Spanish guide)
- Extracts pregenerated location names
- Identifies place types from context

**LoreBuilder**
- Generates narrative lore using templates
- Customizes lore based on place type
- Integrates characteristics into lore text

**EnclaveLorelibrary**
- Orchestrates the entire pipeline
- Manages deduplication
- Handles export to JSON and Markdown

### Place Types

Each place type has specialized lore templates:

| Type | Purpose | Examples |
|------|---------|----------|
| Shop | Commercial venues | Blacksmith, Baker, Jeweler, Mage |
| Service | Essential services | Inn, Stables, Healer, Guide |
| Worship | Spiritual locations | Temple, Shrine, Altar |
| Location | General landmarks | Market, Plaza, Street |
| District | City sections | Noble Quarter, Market District |
| Fortification | Defensive structures | Castle, Tower, Gate |

## Customization

### Adding Custom Lore Templates

Edit the `self.lore_templates` dictionary in the `LoreBuilder` class:

```python
PlaceType.SHOP: [
    "Your custom template with {name} placeholder",
    "Another template variation for {name}",
]
```

### Modifying Place Extraction

Override the extraction methods in `EnclaveAnalysisExtractor` or `EnclavesMarkdownExtractor`:

```python
def extract_custom_places(self) -> List[Place]:
    # Your custom extraction logic
    return places
```

### Changing Export Formats

Add new export methods to `EnclaveLorelibrary`:

```python
def export_csv(self, output_path: str) -> None:
    # Your CSV export logic
    pass
```

## Example Output

### Generated Lore Sample

**Blacksmith** (shop)

> Blacksmith has long been a cornerstone of commerce in the enclave. Merchants from distant lands seek it out for its renowned quality and fair dealings. Its essence is tied to Shops, Commercial, Trade.

**Temple** (worship)

> Sacred ground, the Temple has been a place of faith and contemplation for generations. Its essence is tied to Religion, Culture, Community.

**Inn** (service)

> Many have relied upon the Inn in their time of need. Its reputation extends far beyond the enclave's borders. Its essence is tied to Essential, Lodging, Community.

## Statistics

Current extraction yields:
- **120 unique places** across both source documents
- **13 shops** - commercial establishments
- **7 services** - essential facilities
- **3 worship places** - religious locations
- **97 locations** - general landmarks

## Integration with City Generation

This lore can be integrated with the broader Fantasy Society framework:

1. Extract city structure from watabou JSON
2. Map city districts to enclave types
3. Populate districts with generated places
4. Enrich with lore from this builder
5. Generate NPCs tied to places (future enhancement)

## Future Enhancements

📋 Potential improvements:
- NPC generation tied to places
- Encounter hook generation per location
- Rumor/plot hook generation
- Cross-referencing between places
- Conflict relationship mapping
- Wealth/crime impact on place lore
- Multi-language support (Spanish extraction already works)

## Source Documents

**ENCLAVE_ANALYSIS.md**
- Comprehensive analysis of enclave generation tables
- Settlement types: Trading Posts, Villages, Villas, Cities, Capitals
- Generation process with modifiers and lookup tables

**enclaves/enclaves.md**
- Official Spanish enclave generation guide
- Pregenerated examples with locations
- Complete place reference

## License

Enclave generation based on "Enclaves Espectaculares" by Nord Games LLC
- Spanish edition by Nosolorol Ediciones
- Original author: Andrew Geertsen

This builder script is provided for game master reference and world-building assistance.

## Contributing

To enhance the lore builder:

1. Test place extraction accuracy
2. Add new place types
3. Create domain-specific lore templates
4. Improve multi-language support
5. Add validation and error handling

---

**Last Updated:** 2026-12-07
**Version:** 1.0
**Status:** Stable - Ready for use in campaign preparation
