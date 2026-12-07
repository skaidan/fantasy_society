#!/usr/bin/env python3
"""
Enclave Lore Builder
Generates narrative lore from places and locations in enclaves based on
enclaves.md and ENCLAVE_ANALYSIS.md
"""

import re
import json
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from enum import Enum


class PlaceType(Enum):
    """Types of places found in enclaves"""
    SHOP = "shop"
    SERVICE = "service"
    WORSHIP = "worship"
    LOCATION = "location"
    DISTRICT = "district"
    FORTIFICATION = "fortification"


@dataclass
class Place:
    """Represents a place within an enclave"""
    name: str
    place_type: PlaceType
    description: str
    enclave_type: str
    related_characteristics: List[str]
    lore: str = ""


class EnclaveAnalysisExtractor:
    """Extracts place information from ENCLAVE_ANALYSIS.md"""
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.content = self._read_file()
        self.places: List[Place] = []
        
    def _read_file(self) -> str:
        """Read the analysis file"""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"File not found: {self.file_path}")
            return ""
    
    def extract_places_from_analysis(self) -> List[Place]:
        """Extract places mentioned in PASO 3 (LUGARES DE INTERÉS)"""
        places = []
        
        # Extract shops section
        shops_match = re.search(r'#### Shops.*?(?=####|\Z)', self.content, re.DOTALL)
        if shops_match:
            shops_section = shops_match.group(0)
            shop_examples = re.findall(
                r'(Baker|Butcher|Cooper|Carpenter|Herbalist|Blacksmith|Tailor|Alchemist|Artist|Bank|Jeweler|Mage|Armor Smith)',
                shops_section
            )
            for shop in set(shop_examples):
                places.append(Place(
                    name=shop,
                    place_type=PlaceType.SHOP,
                    description=f"A shop specializing in {shop.lower()} services",
                    enclave_type="general",
                    related_characteristics=["Shops", "Commercial", "Trade"],
                ))
        
        # Extract services section
        services_match = re.search(r'#### Services.*?(?=####|\Z)', self.content, re.DOTALL)
        if services_match:
            services_section = services_match.group(0)
            service_examples = re.findall(
                r'(Stables|Moneylenders|Hired Blades|Healers|Lodging|Guides|Inn)',
                services_section
            )
            for service in set(service_examples):
                places.append(Place(
                    name=service,
                    place_type=PlaceType.SERVICE,
                    description=f"A service provider offering {service.lower()}",
                    enclave_type="general",
                    related_characteristics=["Services", "Essential", "Commerce"],
                ))
        
        # Extract worship places
        worship_match = re.search(r'#### Places of Worship.*?(?=####|\Z)', self.content, re.DOTALL)
        if worship_match:
            worship_section = worship_match.group(0)
            worship_examples = re.findall(r'(Temple|Shrine|Cult location)', worship_section)
            for place in set(worship_examples):
                places.append(Place(
                    name=place,
                    place_type=PlaceType.WORSHIP,
                    description=f"A place of spiritual gathering and worship",
                    enclave_type="general",
                    related_characteristics=["Religion", "Culture", "Community"],
                ))
        
        self.places.extend(places)
        return places


class EnclavesMarkdownExtractor:
    """Extracts place information from enclaves.md (Spanish guide)"""
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.content = self._read_file()
        self.places: List[Place] = []
    
    def _read_file(self) -> str:
        """Read the enclaves markdown file"""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"File not found: {self.file_path}")
            return ""
    
    def extract_pregenerated_places(self) -> List[Place]:
        """Extract pregenerated enclave descriptions and their places"""
        places = []
        
        # Look for pregenerated enclave sections
        enclave_sections = re.findall(
            r'### (.+?)(?=###|\Z)',
            self.content,
            re.DOTALL
        )
        
        for section in enclave_sections:
            # Extract location/place names (capitalized words followed by description)
            location_matches = re.findall(
                r'\*\*([A-Z][a-záéíóúñ\s]+)\*\*',
                section
            )
            
            for location in location_matches:
                places.append(Place(
                    name=location.strip(),
                    place_type=PlaceType.LOCATION,
                    description=f"A location found in pregenerated enclaves",
                    enclave_type="pregenerated",
                    related_characteristics=["Location", "Landmark"],
                ))
        
        self.places.extend(places)
        return places


class LoreBuilder:
    """Builds narrative lore for places"""
    
    def __init__(self):
        self.lore_templates = {
            PlaceType.SHOP: [
                "{name} has long been a cornerstone of commerce in the enclave. Merchants from distant lands seek it out for its renowned quality and fair dealings.",
                "The {name} stands as a testament to craftsmanship and trade. Stories echo within its walls of deals struck and fortunes made.",
                "Travelers know the {name} as a trusted waypoint. It has weathered many seasons and economic shifts.",
            ],
            PlaceType.SERVICE: [
                "The {name} serves as a vital institution in the enclave, offering essential support to residents and visitors alike.",
                "Many have relied upon the {name} in their time of need. Its reputation extends far beyond the enclave's borders.",
                "The {name} operates as a nexus of activity, where stories intersect and fortunes are determined.",
            ],
            PlaceType.WORSHIP: [
                "The {name} stands as a spiritual anchor for the community. Believers gather here to find solace and connection.",
                "Sacred ground, the {name} has been a place of faith and contemplation for generations.",
                "The {name} houses the collective beliefs and hopes of the enclave's people.",
            ],
            PlaceType.LOCATION: [
                "The {name} exists as a defining feature of the enclave, shaping its character and culture.",
                "Locals and travelers alike recognize the {name} as a critical landmark in the settlement's geography.",
                "The {name} holds significance both practical and symbolic for those who inhabit the enclave.",
            ],
            PlaceType.DISTRICT: [
                "The {name} district represents a distinct character within the enclave, with its own culture and traditions.",
                "The {name} thrives as its own micro-community, though bound to the larger settlement.",
            ],
            PlaceType.FORTIFICATION: [
                "The {name} stands as a bulwark against threats, both real and imagined.",
                "Built with purpose and reinforced by necessity, the {name} represents the enclave's commitment to survival.",
            ],
        }
    
    def generate_lore(self, place: Place) -> str:
        """Generate narrative lore for a place"""
        import random
        
        templates = self.lore_templates.get(place.place_type, self.lore_templates[PlaceType.LOCATION])
        template = random.choice(templates)
        
        lore = template.format(name=place.name)
        
        # Add related characteristics
        if place.related_characteristics:
            characteristics_str = ", ".join(place.related_characteristics)
            lore += f" Its essence is tied to {characteristics_str}."
        
        return lore
    
    def enrich_places_with_lore(self, places: List[Place]) -> List[Place]:
        """Add lore to all places"""
        for place in places:
            place.lore = self.generate_lore(place)
        return places


class EnclaveLorelibrary:
    """Main orchestrator for building enclave lore"""
    
    def __init__(self, analysis_path: str, enclaves_path: str):
        self.analysis_extractor = EnclaveAnalysisExtractor(analysis_path)
        self.enclaves_extractor = EnclavesMarkdownExtractor(enclaves_path)
        self.lore_builder = LoreBuilder()
        self.all_places: List[Place] = []
    
    def build(self) -> List[Place]:
        """Build lore from both sources"""
        print("Extracting places from ENCLAVE_ANALYSIS.md...")
        self.all_places.extend(self.analysis_extractor.extract_places_from_analysis())
        
        print(f"Extracted {len(self.analysis_extractor.places)} places from analysis")
        
        print("\nExtracting places from enclaves.md...")
        self.all_places.extend(self.enclaves_extractor.extract_pregenerated_places())
        
        print(f"Extracted {len(self.enclaves_extractor.places)} places from enclaves")
        
        # Remove duplicates by name
        seen = set()
        unique_places = []
        for place in self.all_places:
            if place.name.lower() not in seen:
                seen.add(place.name.lower())
                unique_places.append(place)
        
        self.all_places = unique_places
        
        print(f"\nTotal unique places: {len(self.all_places)}")
        
        # Generate lore
        print("\nGenerating lore for all places...")
        self.all_places = self.lore_builder.enrich_places_with_lore(self.all_places)
        
        return self.all_places
    
    def export_json(self, output_path: str) -> None:
        """Export lore as JSON"""
        data = {
            "metadata": {
                "total_places": len(self.all_places),
                "source_files": [
                    "ENCLAVE_ANALYSIS.md",
                    "enclaves.md"
                ]
            },
            "places": [
                {
                    "name": place.name,
                    "type": place.place_type.value,
                    "description": place.description,
                    "enclave_type": place.enclave_type,
                    "characteristics": place.related_characteristics,
                    "lore": place.lore
                }
                for place in self.all_places
            ]
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"\nLore exported to: {output_path}")
    
    def export_markdown(self, output_path: str) -> None:
        """Export lore as Markdown"""
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("# Enclave Places Lore\n\n")
            f.write("Generated from ENCLAVE_ANALYSIS.md and enclaves.md\n\n")
            
            # Group by place type
            by_type = {}
            for place in self.all_places:
                place_type = place.place_type.value
                if place_type not in by_type:
                    by_type[place_type] = []
                by_type[place_type].append(place)
            
            # Write organized lore
            for place_type, places in sorted(by_type.items()):
                f.write(f"## {place_type.title()}\n\n")
                
                for place in sorted(places, key=lambda p: p.name):
                    f.write(f"### {place.name}\n\n")
                    f.write(f"**Type:** {place.place_type.value}\n")
                    f.write(f"**Description:** {place.description}\n")
                    f.write(f"**Enclave Context:** {place.enclave_type}\n")
                    
                    if place.related_characteristics:
                        f.write(f"**Characteristics:** {', '.join(place.related_characteristics)}\n")
                    
                    f.write(f"\n**Lore:**\n\n{place.lore}\n\n")
                    f.write("---\n\n")
        
        print(f"Markdown lore exported to: {output_path}")
    
    def print_summary(self) -> None:
        """Print summary of generated lore"""
        print("\n" + "="*60)
        print("ENCLAVE LORE SUMMARY")
        print("="*60)
        print(f"\nTotal Places: {len(self.all_places)}\n")
        
        # Group by type
        by_type = {}
        for place in self.all_places:
            place_type = place.place_type.value
            if place_type not in by_type:
                by_type[place_type] = 0
            by_type[place_type] += 1
        
        print("Places by Type:")
        for place_type, count in sorted(by_type.items()):
            print(f"  {place_type.title()}: {count}")
        
        print(f"\nTop 5 Places with Lore:")
        for i, place in enumerate(self.all_places[:5], 1):
            print(f"\n{i}. {place.name} ({place.place_type.value})")
            print(f"   {place.lore[:100]}...")


def main():
    """Main entry point"""
    # Setup paths
    base_path = Path("/workspaces/fantasy_society")
    analysis_path = base_path / "ENCLAVE_ANALYSIS.md"
    enclaves_path = base_path / "enclaves" / "enclaves.md"
    
    # Create lore builder
    library = EnclaveLorelibrary(str(analysis_path), str(enclaves_path))
    
    # Build lore
    places = library.build()
    
    # Export results
    output_dir = base_path / "enclave_lore"
    output_dir.mkdir(exist_ok=True)
    
    library.export_json(str(output_dir / "enclave_lore.json"))
    library.export_markdown(str(output_dir / "enclave_lore.md"))
    
    # Print summary
    library.print_summary()


if __name__ == "__main__":
    main()
