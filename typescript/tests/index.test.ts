import {
  BuildingClassifier,
  City,
  CityAnalyzer,
  CityJsonParser,
  CityValidator,
  PopulationDistributor,
  createRng,
} from '../src/index';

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
});
