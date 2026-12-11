import { CityValidator } from '../../src/validators/index';

describe('CityValidator', () => {
  let validator: CityValidator;

  beforeEach(() => {
    validator = new CityValidator();
  });

  const errorsOf = (data: unknown): string[] => {
    const result = validator.validate(data);
    return result.ok ? [] : result.errors;
  };

  it('rejects a bad feature beyond the first three', () => {
    const features = [{ type: 'Feature' }, { type: 'Feature' }, { type: 'Feature' }, { id: 'x' }];
    expect(errorsOf({ type: 'FeatureCollection', features })).toContain(
      'features[3].type must be a string'
    );
    expect(
      errorsOf({ type: 'FeatureCollection', features: [{ type: 'Feature' }, null] })
    ).toContain('features[1] must be an object');
  });

  it('requires coordinates for buildings and geometries for districts', () => {
    const result = errorsOf({
      type: 'FeatureCollection',
      features: [
        { id: 'buildings', type: 'MultiPolygon' },
        { id: 'districts', type: 'GeometryCollection' },
      ],
    });
    expect(result).toHaveLength(2);
  });

  it('returns the typed value on success and errors on failure', () => {
    const data = {
      type: 'FeatureCollection',
      features: [{ id: 'values', type: 'FeatureCollection' }],
    };
    const ok = validator.validate(data);
    expect(ok.ok).toBe(true);
    if (ok.ok) expect(ok.value).toBe(data);

    const bad = validator.validate(null);
    expect(bad).toEqual({ ok: false, errors: ['Data must be an object'] });
  });

  describe('validate - Valid data', () => {
    it('should accept valid city data', () => {
      const validData = {
        type: 'FeatureCollection',
        features: [
          {
            id: 'values',
            type: 'FeatureCollection',
            generator: 'mfcg',
            version: '0.11.5',
            roadWidth: 4,
            wallThickness: 2,
            towerRadius: 15,
            riverWidth: 3,
          },
        ],
      };

      const errors = errorsOf(validData);

      expect(errors).toHaveLength(0);
    });

    it('should accept data with multiple features', () => {
      const completeData = {
        type: 'FeatureCollection',
        features: [
          {
            id: 'values',
            type: 'FeatureCollection',
            generator: 'mfcg',
            version: '0.11.5',
            roadWidth: 4,
            wallThickness: 2,
            towerRadius: 15,
            riverWidth: 3,
          },
          {
            id: 'buildings',
            type: 'MultiPolygon',
            coordinates: [],
          },
        ],
      };

      const errors = errorsOf(completeData);

      expect(errors).toHaveLength(0);
    });

    it('should accept data with any additional fields', () => {
      const dataWithExtras = {
        type: 'FeatureCollection',
        features: [
          {
            id: 'values',
            type: 'FeatureCollection',
            generator: 'mfcg',
            version: '0.11.5',
            roadWidth: 4,
            wallThickness: 2,
            towerRadius: 15,
            riverWidth: 3,
          },
        ],
        bbox: null,
      };

      const errors = errorsOf(dataWithExtras);

      expect(errors).toHaveLength(0);
    });
  });

  describe('validate - Invalid data structure', () => {
    it('should reject non-object data', () => {
      const errors = errorsOf('not an object');

      expect(errors).toContain('Data must be an object');
    });

    it('should reject array data', () => {
      const errors = errorsOf([]);

      expect(errors).toContain('Data must be an object');
    });

    it('should reject null data', () => {
      const errors = errorsOf(null);

      expect(errors).toContain('Data must be an object');
    });

    it('should reject data missing type FeatureCollection', () => {
      const errors = errorsOf({
        features: [
          {
            id: 'values',
            type: 'FeatureCollection',
            generator: 'mfcg',
            version: '0.11.5',
            roadWidth: 4,
            wallThickness: 2,
            towerRadius: 15,
            riverWidth: 3,
          },
        ],
      });

      expect(errors).toContain('type must be "FeatureCollection"');
    });

    it('should reject data missing features', () => {
      const errors = errorsOf({
        type: 'FeatureCollection',
      });

      expect(errors).toContain('features must be an array');
    });

    it('should reject empty features array', () => {
      const errors = errorsOf({
        type: 'FeatureCollection',
        features: [],
      });

      expect(errors).toContain('features array must not be empty');
    });

    it('should reject non-object feature', () => {
      const errors = errorsOf({
        type: 'FeatureCollection',
        features: ['not an object'],
      });

      expect(errors).toContain('features[0] must be an object');
    });
  });
});
