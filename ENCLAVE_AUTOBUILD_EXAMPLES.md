# Enclave Autobuild System - Examples

This document provides practical examples for using the Enclave Autobuild System with all 6 settlement types.

## Table of Contents

1. [Quick Start](#quick-start)
2. [Settlement Type Examples](#settlement-type-examples)
3. [Batch Operations](#batch-operations)
4. [Export and Display](#export-and-display)
5. [Advanced Usage](#advanced-usage)

---

## Quick Start

### Installation and Setup

```python
# Import the system
from enclave_autobuild_system import (
    EnclavAutobuildSystem,
    SettlementType,
    Settlement
)

# Create an instance
system = EnclavAutobuildSystem()
```

### Generate Your First Settlement

```python
# Generate a random trading post
settlement = system.generate_settlement(SettlementType.TRADING_POST)
print(settlement.name)
print(settlement.lore)
```

---

## Settlement Type Examples

### Example 1: Trading Post

A small commerce hub catering to travelers.

```python
# Generate a specific trading post
post = system.generate_settlement(
    settlement_type=SettlementType.TRADING_POST,
    seed=12345
)

# Display basic info
print(f"Name: {post.name}")
print(f"Location: {post.location}")
print(f"Size: {post.size}")
print(f"Specialty: {post.specialty}")
print(f"Visitor Flow: {post.visitor_flow}")
print(f"Crime Rate: {post.crime_rate}")
print(f"Wealth: {post.wealth}")

# List establishments
print(f"\nShops ({len(post.shops)}):")
for shop in post.shops[:5]:
    print(f"  - {shop}")

print(f"\nServices ({len(post.services)}):")
for service in post.services:
    print(f"  - {service}")

# Full narrative
print(f"\nLore:\n{post.lore}")
```

**Output Example:**
```
Name: Trading Post #666
Location: Mountains - Rocky pass or high peak
Size: Medium
Specialty: Food and beverage
Visitor Flow: Masses - Constant flow
Crime Rate: Scarce crime
Wealth: Average

Shops (15):
  - Weaver
  - Butcher
  - Scribe
  - Bank
  - Mage's Tower
...

Services (4):
  - Healer
  - Hired Blades
  - Caravan Master
  - Stables

Lore:
Trading Post: Trading Post #666

LOCATION: Mountains - Rocky pass or high peak
AGE: Established
SPECIALTY: Food and beverage
...
```

---

### Example 2: Village

A rural agricultural settlement with community focus.

```python
# Generate a village
village = system.generate_settlement(
    settlement_type=SettlementType.VILLAGE,
    seed=54321
)

print(f"Name: {village.name}")
print(f"Location: {village.location}")
print(f"Age: {village.age}")
print(f"Size: {village.size}")

# Village-specific features
if hasattr(village, 'resources'):
    print(f"Resources: {village.resources}")

if hasattr(village, 'adversities'):
    print(f"\nAdversities ({len(village.adversities)}):")
    for adversity in village.adversities:
        print(f"  - {adversity.get('type')}: {adversity.get('severity')}")

if hasattr(village, 'community'):
    print(f"Community Type: {village.community}")

# Display lore
print(f"\nLore:\n{village.lore}")
```

**Output Example:**
```
Name: Village #856
Location: Forest - Woodland resources
Age: Established
Size: Tiny

Resources: Grain and livestock

Adversities (2):
  - bandits: moderate
  - famine: minor

Community Type: Farming community

Lore:
Village: Village #856

LOCATION: Forest - Woodland resources
AGE: Established
...
```

---

### Example 3: Villa

A hybrid settlement combining commerce and estates.

```python
# Generate a villa
villa = system.generate_settlement(
    settlement_type=SettlementType.VILLA,
    seed=99999
)

print(f"Name: {villa.name}")
print(f"Location: {villa.location}")
print(f"Size: {villa.size}")

# Villa combines trading post and village features
print(f"Specialty: {villa.specialty}")
print(f"Shops: {', '.join(villa.shops[:5])}...")

if hasattr(villa, 'estate_features'):
    print(f"Estate Features: {villa.estate_features}")

print(f"\nLore:\n{villa.lore}")
```

---

### Example 4: City with Districts

A large urban center organized into distinct districts.

```python
# Generate a city
city = system.generate_settlement(
    settlement_type=SettlementType.CITY,
    seed=11111
)

print(f"Name: {city.name}")
print(f"Location: {city.location}")
print(f"Age: {city.age}")
print(f"Government: {city.government if hasattr(city, 'government') else 'N/A'}")

# Display districts
if hasattr(city, 'districts'):
    print(f"\nDistricts ({len(city.districts)}):")
    for i, district in enumerate(city.districts, 1):
        print(f"\n  {i}. {district['name']}")
        print(f"     Population: {district.get('population_level', 'N/A')}")
        print(f"     Wealth: {district.get('wealth_level', 'N/A')}")
        if 'characteristics' in district:
            print(f"     Characteristics: {', '.join(district['characteristics'][:3])}...")

# Show landmarks if available
if hasattr(city, 'landmarks'):
    print(f"\nLandmarks ({len(city.landmarks)}):")
    for landmark in city.landmarks[:5]:
        print(f"  - {landmark}")

print(f"\nLore:\n{city.lore[:500]}...")
```

**Output Example:**
```
Name: City #330
Location: Crossroads
Age: Young
Government: Theocracy

Districts (4):

  1. Market Square
     Population: Small
     Wealth: Rich
     Characteristics: Bustling, Commercial...

  2. Slums
     Population: Small
     Wealth: Poor
     Characteristics: Overcrowded, Dangerous...

  3. Temple Quarter
     Population: Small
     Wealth: Poor
     Characteristics: Religious, Peaceful...

  4. Noble Quarter
     Population: Small
     Wealth: Rich
     Characteristics: Luxurious, Exclusive...

Landmarks (5):
  - Grand Temple
  - Market Hall
  - Town Guard Barracks
...
```

---

### Example 5: Capital

A grand city serving as regional seat of power.

```python
# Generate a capital
capital = system.generate_settlement(
    settlement_type=SettlementType.CAPITAL,
    seed=22222
)

print(f"Name: {capital.name}")
print(f"Location: {capital.location}")
print(f"Size: {capital.size}")

# Capital-specific features
if hasattr(capital, 'regions_influenced'):
    print(f"Regions Influenced: {capital.regions_influenced}")

if hasattr(capital, 'government'):
    print(f"Government: {capital.government}")

if hasattr(capital, 'government_buildings'):
    print(f"\nGovernment Buildings:")
    for building in capital.government_buildings:
        print(f"  - {building}")

if hasattr(capital, 'districts'):
    print(f"\nDistricts ({len(capital.districts)}):")
    for district in capital.districts[:3]:
        print(f"  - {district['name']}")

print(f"\nLore:\n{capital.lore[:500]}...")
```

---

### Example 6: Fortification

A military installation with garrison and defensive capabilities.

```python
# Generate a fortification
fort = system.generate_settlement(
    settlement_type=SettlementType.FORTIFICATION,
    seed=33333
)

print(f"Name: {fort.name}")
print(f"Location: {fort.location}")
print(f"Age: {fort.age}")

# Military features
if hasattr(fort, 'fort_type'):
    print(f"Type: {fort.fort_type}")

if hasattr(fort, 'garrison_size'):
    print(f"Garrison Size: {fort.garrison_size}")

if hasattr(fort, 'garrison_soldiers'):
    print(f"Soldiers: {fort.garrison_soldiers}")

if hasattr(fort, 'purpose'):
    print(f"Purpose: {fort.purpose}")

if hasattr(fort, 'commander'):
    print(f"Commander: {fort.commander}")

if hasattr(fort, 'morale'):
    print(f"Morale: {fort.morale}")

if hasattr(fort, 'condition'):
    print(f"Condition: {fort.condition}")

if hasattr(fort, 'military_facilities'):
    print(f"\nMilitary Facilities:")
    for facility in fort.military_facilities[:5]:
        print(f"  - {facility}")

print(f"\nLore:\n{fort.lore}")
```

**Output Example:**
```
Name: Fort #340
Location: Forest Outpost
Age: Ancient

Type: Castle
Garrison Size: Large
Soldiers: 195
Purpose: Prisoner Holding
Commander: Royal Officer
Morale: Fair
Condition: Poor

Military Facilities:
  - Barracks
  - Armory
  - Training Grounds
  - Watchtower
  - Prison

Lore:
Fortification: Fort #340

TYPE: Castle
LOCATION: Forest Outpost
...
```

---

## Batch Operations

### Generate Multiple Settlements of Same Type

```python
# Generate 5 trading posts
posts = system.generate_multiple(5, settlement_type=SettlementType.TRADING_POST)

print(f"Generated {len(posts)} trading posts:")
for post in posts:
    print(f"  - {post.name:30} | Size: {post.size:8} | Attitude: {post.attitude}")
```

### Generate Mixed Settlement Types

```python
# Generate a variety of settlements
all_types = list(SettlementType)
settlements = []

for i in range(12):
    settlement_type = all_types[i % len(all_types)]
    settlement = system.generate_settlement(
        settlement_type=settlement_type,
        seed=5000 + i
    )
    settlements.append(settlement)

# Display summary
print("Generated Settlements:")
for settlement in settlements:
    print(f"  {settlement.type.name:15} | {settlement.name:30} | Size: {settlement.size}")
```

### Batch Generation with Statistics

```python
# Generate 100 random settlements and analyze
settlements = []
type_counts = {t: 0 for t in SettlementType}
size_counts = {}

for i in range(100):
    settlement = system.generate_settlement(seed=1000 + i)
    settlements.append(settlement)
    type_counts[settlement.type] += 1
    
    size = str(settlement.size)
    size_counts[size] = size_counts.get(size, 0) + 1

print("Settlement Type Distribution:")
for stype, count in sorted(type_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"  {stype.name:15}: {count:3} ({count/100*100:5.1f}%)")

print("\nSettlement Size Distribution:")
for size, count in sorted(size_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"  {size:10}: {count:3} ({count/100*100:5.1f}%)")
```

---

## Export and Display

### Export to JSON

```python
# Single settlement to JSON
settlement = system.generate_settlement(SettlementType.CITY, seed=42)
json_str = system.export_to_json(settlement)

# Save to file
with open('city.json', 'w') as f:
    f.write(json_str)

print(json_str)
```

### Export to Text/Narrative

```python
# Single settlement to text
settlement = system.generate_settlement(SettlementType.CITY, seed=42)
text_str = system.export_to_text(settlement)

# Display formatted
print(text_str)

# Save to file
with open('city.txt', 'w') as f:
    f.write(text_str)
```

### Export Multiple Settlements

```python
# Generate batch
settlements = system.generate_multiple(5, settlement_type=SettlementType.TRADING_POST)

# Export all as JSON array
import json
json_array = json.dumps(
    [
        json.loads(system.export_to_json(s))
        for s in settlements
    ],
    indent=2
)

with open('trading_posts.json', 'w') as f:
    f.write(json_array)

# Export all as text
with open('trading_posts.txt', 'w') as f:
    for settlement in settlements:
        f.write(system.export_to_text(settlement))
        f.write("\n" + "=" * 70 + "\n\n")
```

### Create a Settlement Report

```python
# Generate diverse settlements
def generate_report(filename):
    with open(filename, 'w') as f:
        f.write("ENCLAVE AUTOBUILD SYSTEM - SETTLEMENT REPORT\n")
        f.write("=" * 70 + "\n\n")
        
        for settlement_type in SettlementType:
            settlement = system.generate_settlement(
                settlement_type=settlement_type,
                seed=42000 + hash(settlement_type.name) % 1000
            )
            
            f.write(f"## {settlement_type.name}\n\n")
            f.write(f"**Name**: {settlement.name}\n")
            f.write(f"**Location**: {settlement.location}\n")
            f.write(f"**Size**: {settlement.size}\n")
            f.write(f"\n{settlement.lore}\n\n")
            f.write("-" * 70 + "\n\n")

generate_report('settlement_report.md')
```

---

## Advanced Usage

### Seeded Generation for Reproducibility

```python
# Same seed produces identical results
def generate_with_seed(seed):
    return system.generate_settlement(
        settlement_type=SettlementType.CITY,
        seed=seed
    )

city1 = generate_with_seed(12345)
city2 = generate_with_seed(12345)

assert city1.name == city2.name
assert city1.lore == city2.lore
print(f"Reproducible: {city1.name}")
```

### Direct Property Access

```python
# Access settlement properties directly
settlement = system.generate_settlement(SettlementType.TRADING_POST, seed=42)

# Get as dictionary
settlement_dict = {
    'name': settlement.name,
    'location': settlement.location,
    'size': settlement.size,
    'attitude': settlement.attitude,
    'shops': len(settlement.shops),
    'services': settlement.services,
    'lore_length': len(settlement.lore)
}

for key, value in settlement_dict.items():
    print(f"{key}: {value}")
```

### Custom Settlement Analysis

```python
# Analyze settlement characteristics
def analyze_settlement(settlement):
    analysis = {
        'name': settlement.name,
        'type': settlement.type.name,
        'location': settlement.location,
        'size': settlement.size,
        'properties': {}
    }
    
    # Collect all properties
    for attr in dir(settlement):
        if not attr.startswith('_'):
            try:
                value = getattr(settlement, attr)
                if not callable(value):
                    if isinstance(value, (str, int, float, bool)):
                        analysis['properties'][attr] = value
                    elif isinstance(value, (list, dict)):
                        if isinstance(value, list):
                            analysis['properties'][attr] = len(value)
                        else:
                            analysis['properties'][attr] = len(value)
            except:
                pass
    
    return analysis

settlement = system.generate_settlement(SettlementType.CITY, seed=42)
analysis = analyze_settlement(settlement)

print(f"Settlement Analysis: {settlement.name}")
for key, value in analysis.items():
    if key != 'properties':
        print(f"  {key}: {value}")

print(f"\nProperties ({len(analysis['properties'])}):")
for prop, val in sorted(analysis['properties'].items()):
    print(f"  {prop}: {val}")
```

### Performance Testing

```python
import time

def benchmark_settlement_type(settlement_type, count=100):
    start = time.time()
    
    for i in range(count):
        system.generate_settlement(
            settlement_type=settlement_type,
            seed=10000 + i
        )
    
    elapsed = time.time() - start
    per_settlement = (elapsed / count) * 1000
    
    return {
        'type': settlement_type.name,
        'count': count,
        'total_time': elapsed,
        'per_settlement': per_settlement,
        'rate': count / elapsed
    }

# Benchmark all types
print("Performance Benchmarks:")
print("-" * 60)
print(f"{'Type':<15} {'Time/Settlement':<20} {'Rate':<15}")
print("-" * 60)

for stype in SettlementType:
    results = benchmark_settlement_type(stype, 50)
    print(f"{results['type']:<15} {results['per_settlement']:>6.2f}ms {'':>10} {results['rate']:>7.1f}/sec")
```

---

## Tips and Best Practices

1. **Use Seeds for Reproducibility**: Always provide a seed if you need consistent results
2. **Batch Processing**: Generate multiple settlements in a loop for efficiency
3. **Type-Specific Checks**: Use `hasattr()` to check for type-specific attributes before access
4. **Export Format Choice**: Use JSON for data storage, text for display
5. **Performance**: Generation is fast enough for real-time use (sub-millisecond)
6. **Error Handling**: Wrap generation in try/except for production code

---

## Conclusion

The Enclave Autobuild System provides flexible, powerful settlement generation with clean APIs for all 6 settlement types. Use these examples as templates for your own settlement generation workflows.
