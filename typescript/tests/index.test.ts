import {
  BuildingClassifier,
  City,
  CityAnalyzer,
  CityJsonParser,
  CityValidator,
  PopulationDistributor,
  createRng,
} from '../src/index';
import type { Building, BuildingOccupancy, BuildingType, District } from '../src/index';

describe('package entry', () => {
  it('exports the public API', () => {
    expect(BuildingClassifier).toBeDefined();
    expect(CityAnalyzer).toBeDefined();
    expect(PopulationDistributor).toBeDefined();
    expect(CityJsonParser).toBeDefined();
    expect(CityValidator).toBeDefined();
    expect(City).toBeDefined();
    expect(typeof createRng).toBe('function');
  });

  it('exposes city-config and population types from the package root', () => {
    const type: BuildingType = 'temple';
    const buildings: Building[] = new BuildingClassifier(
      new City({ type: 'FeatureCollection', features: [] }),
      { seed: 1 }
    ).classifyAllBuildings();
    const districts: District[] = [];
    const occupancy: BuildingOccupancy[] = [];
    expect([type, buildings, districts, occupancy]).toHaveLength(4);
  });
});

describe('package entry and the CLI', () => {
  it('exports the profile API but not the CLI', async () => {
    const api = await import('../src/index');
    expect(typeof api.buildCityProfile).toBe('function');
    expect(typeof api.profileFromJson).toBe('function');
    expect(typeof api.worldProfiles).toBe('function');
    expect(api).not.toHaveProperty('runCli');
    expect(api).not.toHaveProperty('USAGE');
  });
});
