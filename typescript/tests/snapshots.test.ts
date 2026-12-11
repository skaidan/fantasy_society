/**
 * Snapshot tests: pin the deterministic output of classification and
 * population distribution for every bundled sample city.
 */

import fs from 'fs';
import path from 'path';
import { CityJsonParser } from '../src/parsers/CityJsonParser';
import { City } from '../src/models/City';
import { BuildingClassifier } from '../src/services/BuildingClassifier';
import { PopulationDistributor } from '../src/services/PopulationDistributor';
import { generateStatistics } from '../src/services/population/statistics';

const SAMPLES_DIR = path.join(__dirname, '..', '..', 'data', 'samples');
const SAMPLES = ['greenway_wharf', 'moonlight', 'underhill'];
const SEED = 12345;
const POPULATION = 5000;

describe.each(SAMPLES)('snapshot: %s', (name) => {
  const raw = fs.readFileSync(path.join(SAMPLES_DIR, `${name}.json`), 'utf-8');
  const city = new City(new CityJsonParser().parse(raw));

  it('classifies buildings deterministically', () => {
    const buildings = new BuildingClassifier(city, { seed: SEED }).classifyAllBuildings();
    const summary = buildings.map((b) => ({
      id: b.id,
      type: b.type,
      districtId: b.districtId,
      wealth: b.wealth,
      condition: b.condition,
      floors: b.floors,
    }));
    expect(summary).toMatchSnapshot();
  });

  it('distributes population deterministically', () => {
    const classifier = new BuildingClassifier(city, { seed: SEED });
    const buildings = classifier.classifyAllBuildings();
    const distributor = new PopulationDistributor(POPULATION, { seed: SEED });
    const occupancies = distributor.distributePopulation(buildings);
    const stats = generateStatistics(occupancies, POPULATION);
    expect({ occupancies, stats }).toMatchSnapshot();
  });
});
