import {
  characterFromMix,
  characterFromName,
  deriveDistrictCharacter,
} from '../../src/services/districtCharacter';

const CITY = {
  noble_estate: 20,
  merchant_house: 50,
  craftsman_workshop: 200,
  common_house: 700,
  temple: 5,
};

describe('characterFromName', () => {
  it.each([
    ['Southern Slums', 'residential', 'poor'],
    ['Castle', 'noble', 'wealthy'],
    ['Iron Court', 'noble', 'wealthy'],
    ['Fortress', 'administrative', 'moderate'],
    ['Military Ward', 'administrative', 'moderate'],
    ['Deep Docks', 'merchant', 'moderate'],
    ['Cherry Fair', 'merchant', 'moderate'],
    ['The Forge', 'craftsman', 'moderate'],
    ['Old Abbey', 'temple', 'moderate'],
  ])('%s -> %s / %s', (name, type, wealth) => {
    expect(characterFromName(name)).toEqual({ type, wealth });
  });

  it('matches whole words only, ignoring case', () => {
    expect(characterFromName('CASTLE hill')).toEqual({ type: 'noble', wealth: 'wealthy' });
    expect(characterFromName('Courtyard')).toBeNull();
    expect(characterFromName('Fairfield')).toBeNull();
    expect(characterFromName('Green Mire')).toBeNull();
  });

  it('uses the first table row when several words match', () => {
    expect(characterFromName('Castle Slums')?.type).toBe('residential');
  });
});

describe('characterFromMix', () => {
  it('picks a type clearly above the city average', () => {
    const district = { noble_estate: 10, common_house: 90 };
    expect(characterFromMix(district, CITY)).toEqual({ type: 'noble', wealth: 'wealthy' });
  });

  it('ignores a mix close to the city average', () => {
    const district = {
      noble_estate: 2,
      merchant_house: 5,
      craftsman_workshop: 20,
      common_house: 73,
    };
    expect(characterFromMix(district, CITY)).toBeNull();
  });

  it('ignores small districts', () => {
    expect(characterFromMix({ noble_estate: 5, common_house: 5 }, CITY)).toBeNull();
  });

  it('picks the largest excess when several types stand out', () => {
    const district = { merchant_house: 20, craftsman_workshop: 60, common_house: 20 };
    expect(characterFromMix(district, CITY)?.type).toBe('craftsman');
  });
});

describe('deriveDistrictCharacter', () => {
  it('prefers the name over the mix', () => {
    const district = { noble_estate: 50, common_house: 50 };
    expect(deriveDistrictCharacter('Southern Slums', district, CITY).type).toBe('residential');
  });

  it('falls back to the mix, then to mixed/moderate', () => {
    expect(
      deriveDistrictCharacter('Anywhere', { noble_estate: 10, common_house: 90 }, CITY).type
    ).toBe('noble');
    expect(deriveDistrictCharacter('Anywhere', {}, CITY)).toEqual({
      type: 'mixed',
      wealth: 'moderate',
    });
  });
});
