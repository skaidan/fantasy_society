import json
import pytest
from fantasy_society import load_city, parse_city

SAMPLE = {
    "type": "FeatureCollection",
    "features": [
        {"type": "Feature", "id": "buildings",
         "geometry": {"type": "MultiPolygon", "coordinates": [
             [[[0, 0], [1, 0], [1, 1], [0, 0]]],
             [[[2, 2], [3, 2], [3, 3], [2, 2]]]]}},
        {"type": "Feature", "id": "walls",
         "geometry": {"type": "MultiPolygon", "coordinates": []}},
    ],
}


def test_parse():
    city = parse_city(SAMPLE)
    assert len(city.buildings) == 2
    assert city.has_walls
    assert city.layer("rivers") == {}


def test_load(tmp_path):
    p = tmp_path / "Eldoria.json"
    p.write_text(json.dumps(SAMPLE))
    assert load_city(str(p)).name == "Eldoria"


def test_invalid():
    with pytest.raises(ValueError):
        parse_city({"type": "Feature"})
