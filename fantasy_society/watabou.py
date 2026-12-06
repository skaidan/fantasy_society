"""Connector for Watabou's Medieval Fantasy City Generator.

https://watabou.itch.io/medieval-fantasy-city-generator

Use the generator's "Export as GeoJSON" option and load the file here.
"""
import json
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Union


@dataclass
class City:
    name: Optional[str] = None
    layers: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    properties: Dict[str, Any] = field(default_factory=dict)

    def layer(self, layer_id: str) -> Dict[str, Any]:
        """GeoJSON geometry for a layer (e.g. "buildings"), or {} if absent."""
        return self.layers.get(layer_id, {})

    @property
    def buildings(self) -> List[Any]:
        """Building polygons (each a list of linear rings of [x, y] points)."""
        geometry = self.layer("buildings")
        if geometry.get("type") == "MultiPolygon":
            return list(geometry.get("coordinates", []))
        if geometry.get("type") == "Polygon":
            return [geometry.get("coordinates", [])]
        return []

    @property
    def has_walls(self) -> bool:
        return "walls" in self.layers


def parse_city(data: Union[str, Dict[str, Any]], name: Optional[str] = None) -> City:
    """Build a City from GeoJSON text or an already-decoded dict."""
    if isinstance(data, str):
        data = json.loads(data)
    if not isinstance(data, dict) or data.get("type") != "FeatureCollection":
        raise ValueError("Expected a GeoJSON FeatureCollection from Watabou")
    layers: Dict[str, Dict[str, Any]] = {}
    for feature in data.get("features", []):
        layer_id = feature.get("id")
        if layer_id is None:
            layer_id = (feature.get("properties") or {}).get("id")
        if layer_id is not None and feature.get("geometry") is not None:
            layers[str(layer_id)] = feature["geometry"]
    props = data.get("properties") or {}
    return City(name=name or props.get("name"), layers=layers, properties=props)


def load_city(path: str) -> City:
    """Load a Watabou GeoJSON export from a file."""
    import os

    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    return parse_city(text, name=os.path.splitext(os.path.basename(path))[0])
