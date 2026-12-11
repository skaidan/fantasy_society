import fs from 'fs';
import path from 'path';
import { City } from '../../src/models/City';
import { CityAnalyzer } from '../../src/services/CityAnalyzer';
import { BuildingClassifier } from '../../src/services/BuildingClassifier';
import type { BuildingType } from '../../src/types/city-config.types';

const SAMPLES_DIR = path.join(__dirname, '..', '..', '..', 'data', 'samples');
const PUBLIC_TYPES: BuildingType[] = [
  'temple',
  'tavern',
  'inn',
  'market',
  'guardhouse',
  'administrative',
];

describe.each(['greenway_wharf', 'moonlight', 'underhill'])('public buildings: %s', (name) => {
  const city = new City(
    JSON.parse(fs.readFileSync(path.join(SAMPLES_DIR, `${name}.json`), 'utf-8'))
  );

  it('keeps public building types and assigns each building once', () => {
    const classifier = new BuildingClassifier(city, { seed: 12345 });
    const buildings = classifier.classifyAllBuildings();

    // Every input building appears exactly once in the output.
    const inputIds = new CityAnalyzer(city).getBuildings().map((b) => b.id);
    expect(buildings).toHaveLength(inputIds.length);
    expect(buildings.map((b) => b.id).sort()).toEqual([...inputIds].sort());

    const stats = classifier.getClassificationStats(buildings);
    const publicCount = PUBLIC_TYPES.reduce((sum, t) => sum + stats[t], 0);
    expect(publicCount).toBeGreaterThan(0);
  });
});
