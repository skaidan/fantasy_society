# Sample City JSON Exports

This directory contains sample JSON files exported from the [Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator).

## Usage

These samples are used for:
1. Understanding the JSON export format
2. Testing the JSON parser
3. Verifying city parsing, building classification and population distribution

## Files

- `city_small.json` - Small city export (~10x10 grid)
- `city_large.json` - Large city export (~30x30 grid)
- Additional variations with different styles/configurations

## How to Generate New Samples

1. Visit https://watabou.itch.io/medieval-fantasy-city-generator
2. Generate a city of desired size
3. Right-click for context menu
4. Select "Export" or "Save as JSON"
5. Download and save to this directory

## Schema Documentation

See [`docs/JSON_SCHEMA.md`](../docs/JSON_SCHEMA.md) for detailed documentation of the exported JSON format.
