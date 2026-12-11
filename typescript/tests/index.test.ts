import {
  BuildingClassifier,
  City,
  CityAnalyzer,
  CityJsonParser,
  CityValidator,
  PopulationDistributor,
  createSeededRandomMulberry32,
} from '../src/index';

describe('package entry', () => {
  it('exports the public API', () => {
    expect(BuildingClassifier).toBeDefined();
    expect(CityAnalyzer).toBeDefined();
    expect(PopulationDistributor).toBeDefined();
    expect(CityJsonParser).toBeDefined();
    expect(CityValidator).toBeDefined();
    expect(City).toBeDefined();
    expect(typeof createSeededRandomMulberry32).toBe('function');
  });
});
