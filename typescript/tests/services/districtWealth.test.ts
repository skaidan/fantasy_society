import { readFileSync } from 'fs';
import path from 'path';
import { buildCityProfile } from '../../src/services/CityProfile';
import { deriveDistrictCharacter } from '../../src/services/districtCharacter';
import {
  wealthFromScore,
  wealthScores,
  type DistrictEvidence,
} from '../../src/services/districtWealth';
import { City } from '../../src/models/City';
import { CityJsonParser } from '../../src/parsers/CityJsonParser';

const CITY = { noble_estate: 20, merchant_house: 50, common_house: 900, temple: 5 };

function district(over: Partial<DistrictEvidence>): DistrictEvidence {
  return {
    buildingCount: 100,
    medianArea: 100,
    area: 100000,
    centreDistance: 500,
    insideWalls: null,
    counts: { common_house: 100 },
    ...over,
  };
}

const RICH = district({
  medianArea: 220,
  area: 120000,
  centreDistance: 50,
  insideWalls: true,
  counts: { noble_estate: 10, merchant_house: 20, common_house: 70 },
});
const POOR = district({
  medianArea: 40,
  area: 20000,
  centreDistance: 1000,
  insideWalls: false,
});
const MIDDLE = district({ centreDistance: 500, insideWalls: true });

describe('wealthScores', () => {
  it('scores big houses near the centre inside the walls as wealthy', () => {
    const scores = wealthScores([RICH, MIDDLE, POOR, MIDDLE, MIDDLE], CITY);
    expect(wealthFromScore(scores[0])).toBe('wealthy');
  });

  it('scores small dense houses outside the walls as poor', () => {
    const scores = wealthScores([RICH, MIDDLE, POOR, MIDDLE, MIDDLE], CITY);
    expect(wealthFromScore(scores[2])).toBe('poor');
  });

  it('keeps a typical district moderate', () => {
    const scores = wealthScores([RICH, MIDDLE, POOR, MIDDLE, MIDDLE], CITY);
    expect(wealthFromScore(scores[1])).toBe('moderate');
  });

  it('is relative: the same district is richer in a poorer city', () => {
    const alone = wealthScores([MIDDLE, POOR, POOR], CITY)[0];
    const among = wealthScores([MIDDLE, RICH, RICH], CITY)[0];
    expect(alone).toBeGreaterThan(among);
  });

  it('is deterministic and gives 0 where the map says nothing', () => {
    const blank = district({
      buildingCount: 0,
      medianArea: 0,
      area: 0,
      centreDistance: null,
      counts: {},
    });
    expect(wealthScores([blank], CITY)).toEqual([0]);
    expect(wealthScores([RICH, POOR], CITY)).toEqual(wealthScores([RICH, POOR], CITY));
  });
});

describe('name keywords win over the score', () => {
  it('a slum stays poor with a rich score, a castle stays wealthy with a poor one', () => {
    expect(deriveDistrictCharacter('Northern Slums', {}, CITY, 3).wealth).toBe('poor');
    expect(deriveDistrictCharacter('Castle', {}, CITY, -3).wealth).toBe('wealthy');
  });

  it('a moderate name or no name lets the score decide', () => {
    expect(deriveDistrictCharacter('Deep Docks', {}, CITY, -3)).toEqual({
      type: 'merchant',
      wealth: 'poor',
    });
    expect(deriveDistrictCharacter('Anywhere', {}, CITY, 3).wealth).toBe('wealthy');
    expect(deriveDistrictCharacter('Anywhere', {}, CITY).wealth).toBe('moderate');
  });
});

describe('wealth over the sample maps', () => {
  const root = path.join(__dirname, '..', '..', '..', 'data', 'samples');

  it.each(['underhill', 'moonlight', 'greenway_wharf'])(
    '%s has districts of more than one wealth, not all moderate',
    (file) => {
      const raw = new CityJsonParser().parse(readFileSync(path.join(root, `${file}.json`), 'utf8'));
      const profile = buildCityProfile(new City(raw), { name: file, population: 3000, seed: 1 });
      const counts = { wealthy: 0, moderate: 0, poor: 0 };
      for (const d of profile.districts) counts[d.wealth]++;
      const n = profile.districts.length;
      expect(counts.moderate).toBeLessThanOrEqual(n * 0.6);
      expect(counts.poor).toBeGreaterThanOrEqual(1);
      expect(counts.poor).toBeLessThanOrEqual(n * 0.5);
      expect(counts.wealthy).toBeLessThanOrEqual(n * 0.4);
    }
  );
});
