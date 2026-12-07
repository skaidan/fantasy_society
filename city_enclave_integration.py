#!/usr/bin/env python3
"""
City-Enclave Integration System
Connects Enclave Autobuild settlements with Watabou city maps
Allows mapping of generated settlements and their buildings to map coordinates
"""

import json
from dataclasses import dataclass
from typing import List, Dict, Tuple, Optional
from pathlib import Path


@dataclass
class MapCoordinate:
    """A location on the city map"""
    x: float
    y: float
    district: Optional[str] = None
    
    def distance_to(self, other: 'MapCoordinate') -> float:
        """Calculate distance to another coordinate"""
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5


@dataclass
class SpecialBuilding:
    """A special building from an enclave"""
    name: str
    type: str  # "shop", "service", "worship", "military", "support"
    enclave_name: str
    description: Optional[str] = None
    map_location: Optional[MapCoordinate] = None


@dataclass
class EnclaveLocation:
    """An enclave positioned on the map"""
    enclave_name: str
    settlement_type: str
    map_center: MapCoordinate
    radius: float = 100.0
    buildings: List[SpecialBuilding] = None
    
    def __post_init__(self):
        if self.buildings is None:
            self.buildings = []


class CityMapLoader:
    """Loads and parses Watabou city maps"""
    
    def __init__(self, geojson_path: str):
        self.path = Path(geojson_path)
        self.data = self._load()
    
    def _load(self) -> Dict:
        """Load GeoJSON file"""
        with open(self.path, 'r') as f:
            return json.load(f)
    
    def get_map_bounds(self) -> Tuple[Tuple[float, float], Tuple[float, float]]:
        """Get min/max coordinates of the map"""
        earth_feature = None
        for feature in self.data.get('features', []):
            if feature.get('id') == 'earth':
                earth_feature = feature
                break
        
        if not earth_feature:
            return ((0, 0), (1000, 1000))
        
        coords = earth_feature.get('coordinates', [[]])[0]
        xs = [c[0] for c in coords]
        ys = [c[1] for c in coords]
        
        return (
            (min(xs), min(ys)),
            (max(xs), max(ys))
        )
    
    def get_map_center(self) -> MapCoordinate:
        """Get center of the map"""
        (min_x, min_y), (max_x, max_y) = self.get_map_bounds()
        return MapCoordinate(
            x=(min_x + max_x) / 2,
            y=(min_y + max_y) / 2
        )
    
    def get_buildings(self) -> List[Dict]:
        """Get raw building polygons from the map"""
        for feature in self.data.get('features', []):
            if feature.get('id') == 'buildings':
                coords = feature.get('coordinates', [])
                return coords
        return []
    
    def get_districts(self) -> List[Dict]:
        """Get district geometries"""
        for feature in self.data.get('features', []):
            if feature.get('id') == 'districts':
                return feature.get('geometry', {}).get('geometries', [])
        return []


class EnclaveLocationMapper:
    """Maps enclaves and their buildings to city coordinates"""
    
    def __init__(self, city_map: CityMapLoader):
        self.city_map = city_map
        self.enclaves: List[EnclaveLocation] = []
    
    def add_enclave(self, settlement) -> EnclaveLocation:
        """
        Add a generated settlement to the map
        settlement: Generated Settlement object from enclave_autobuild_system
        Returns: EnclaveLocation with positioned buildings
        """
        # Get a random position on the map (or use a placement algorithm)
        map_bounds = self.city_map.get_map_bounds()
        center = self.city_map.get_map_center()
        
        # Create enclave location
        enclave_loc = EnclaveLocation(
            enclave_name=settlement.name,
            settlement_type=settlement.settlement_type.name,
            map_center=center,
            radius=50.0
        )
        
        # Create buildings from the settlement
        buildings = []
        
        # Shops
        for shop in settlement.shops:
            building = SpecialBuilding(
                name=shop,
                type="shop",
                enclave_name=settlement.name,
                description=f"Shop: {shop}"
            )
            buildings.append(building)
        
        # Services
        for service in settlement.services:
            building = SpecialBuilding(
                name=service,
                type="service",
                enclave_name=settlement.name,
                description=f"Service: {service}"
            )
            buildings.append(building)
        
        # Worship places
        for worship in settlement.worship_places:
            building = SpecialBuilding(
                name=worship,
                type="worship",
                enclave_name=settlement.name,
                description=f"Worship: {worship}"
            )
            buildings.append(building)
        
        # Military features (for fortifications)
        if hasattr(settlement, 'military_features') and settlement.military_features:
            for feature in settlement.military_features:
                building = SpecialBuilding(
                    name=feature,
                    type="military",
                    enclave_name=settlement.name,
                    description=f"Military: {feature}"
                )
                buildings.append(building)
        
        # Support features (for fortifications)
        if hasattr(settlement, 'support_features') and settlement.support_features:
            for feature in settlement.support_features:
                building = SpecialBuilding(
                    name=feature,
                    type="support",
                    enclave_name=settlement.name,
                    description=f"Support: {feature}"
                )
                buildings.append(building)
        
        # Assign random map coordinates to buildings near the center
        import random
        for building in buildings:
            angle = random.uniform(0, 2 * 3.14159)
            distance = random.uniform(0, enclave_loc.radius)
            building.map_location = MapCoordinate(
                x=center.x + distance * (angle ** 0.5),
                y=center.y + distance * (angle ** 0.5),
                district=settlement.location
            )
        
        enclave_loc.buildings = buildings
        self.enclaves.append(enclave_loc)
        
        return enclave_loc
    
    def export_to_geojson(self, output_path: str):
        """Export enclaves and buildings as GeoJSON"""
        features = []
        
        for enclave in self.enclaves:
            # Add enclave center as a point
            enclave_feature = {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [enclave.map_center.x, enclave.map_center.y]
                },
                "properties": {
                    "name": enclave.enclave_name,
                    "type": enclave.settlement_type,
                    "building_count": len(enclave.buildings)
                }
            }
            features.append(enclave_feature)
            
            # Add buildings as points
            for building in enclave.buildings:
                if building.map_location:
                    building_feature = {
                        "type": "Feature",
                        "geometry": {
                            "type": "Point",
                            "coordinates": [
                                building.map_location.x,
                                building.map_location.y
                            ]
                        },
                        "properties": {
                            "name": building.name,
                            "building_type": building.type,
                            "enclave": enclave.enclave_name,
                            "description": building.description
                        }
                    }
                    features.append(building_feature)
        
        output = {
            "type": "FeatureCollection",
            "features": features
        }
        
        with open(output_path, 'w') as f:
            json.dump(output, f, indent=2)
    
    def export_to_text_report(self, output_path: str):
        """Export a detailed text report"""
        with open(output_path, 'w') as f:
            f.write("=" * 90 + "\n")
            f.write("CITY-ENCLAVE INTEGRATION REPORT\n")
            f.write("=" * 90 + "\n\n")
            
            # Map information
            bounds = self.city_map.get_map_bounds()
            center = self.city_map.get_map_center()
            f.write("MAP INFORMATION\n")
            f.write("-" * 90 + "\n")
            f.write(f"Bounds: {bounds}\n")
            f.write(f"Center: ({center.x:.2f}, {center.y:.2f})\n")
            f.write(f"City Buildings on map: {len(self.city_map.get_buildings())}\n\n")
            
            # Enclaves
            f.write("GENERATED ENCLAVES\n")
            f.write("-" * 90 + "\n")
            
            for i, enclave in enumerate(self.enclaves, 1):
                f.write(f"\n{i}. {enclave.enclave_name}\n")
                f.write(f"   Type: {enclave.settlement_type}\n")
                f.write(f"   Location: ({enclave.map_center.x:.2f}, {enclave.map_center.y:.2f})\n")
                f.write(f"   Buildings: {len(enclave.buildings)}\n\n")
                
                f.write("   Buildings in this enclave:\n")
                by_type = {}
                for building in enclave.buildings:
                    if building.type not in by_type:
                        by_type[building.type] = []
                    by_type[building.type].append(building)
                
                for btype in sorted(by_type.keys()):
                    buildings = by_type[btype]
                    f.write(f"   {btype.upper()} ({len(buildings)}):\n")
                    for building in buildings[:5]:  # Show first 5
                        loc_str = f"({building.map_location.x:.1f}, {building.map_location.y:.1f})" \
                            if building.map_location else "unplaced"
                        f.write(f"     • {building.name:30s} {loc_str}\n")
                    if len(buildings) > 5:
                        f.write(f"     ... and {len(buildings) - 5} more\n")


# Example usage
if __name__ == "__main__":
    from enclave_autobuild_system import EnclavAutobuildSystem, SettlementType
    
    # Load the city map
    city_map = CityMapLoader("samples/underhill.json")
    print(f"City map bounds: {city_map.get_map_bounds()}")
    print(f"City map center: {city_map.get_map_center()}")
    
    # Create mapper
    mapper = EnclaveLocationMapper(city_map)
    
    # Generate and add settlements
    system = EnclavAutobuildSystem()
    
    # Add a few different settlement types
    for settlement_type in [
        SettlementType.FORTIFICATION,
        SettlementType.CITY,
        SettlementType.VILLAGE
    ]:
        settlement = system.generate_settlement(settlement_type=settlement_type, seed=6578)
        enclave_loc = mapper.add_enclave(settlement)
        print(f"Added {enclave_loc.enclave_name} with {len(enclave_loc.buildings)} buildings")
    
    # Export results
    mapper.export_to_geojson("city_enclaves.geojson")
    mapper.export_to_text_report("city_enclaves_report.txt")
    
    print("\nExported to:")
    print("  - city_enclaves.geojson (view in QGIS or geojson.io)")
    print("  - city_enclaves_report.txt (text report)")
