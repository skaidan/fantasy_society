# fantasy_society
Society generator for fantasy worlds.

## Watabou city connector

Export a city from the [Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator) as GeoJSON, then:

```python
from fantasy_society import load_city
city = load_city("my_city.json")
print(city.name, len(city.buildings), city.has_walls)
```
