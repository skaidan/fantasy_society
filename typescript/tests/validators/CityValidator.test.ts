import { CityValidator } from '../../src/validators/index';

describe('CityValidator', () => {
  let validator: CityValidator;

  beforeEach(() => {
    validator = new CityValidator();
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

      const errors = validator.validate(validData);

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

      const errors = validator.validate(completeData);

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

      const errors = validator.validate(dataWithExtras);

      expect(errors).toHaveLength(0);
    });
  });

  describe('validate - Invalid data structure', () => {
    it('should reject non-object data', () => {
      const errors = validator.validate('not an object');

      expect(errors).toContain('Data must be an object');
    });

    it('should reject array data', () => {
      const errors = validator.validate([]);

      expect(errors).toContain('Data must be an object');
    });

    it('should reject null data', () => {
      const errors = validator.validate(null);

      expect(errors).toContain('Data must be an object');
    });

    it('should reject data missing type FeatureCollection', () => {
      const errors = validator.validate({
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
      const errors = validator.validate({
        type: 'FeatureCollection',
      });

      expect(errors).toContain('features must be an array');
    });

    it('should reject empty features array', () => {
      const errors = validator.validate({
        type: 'FeatureCollection',
        features: [],
      });

      expect(errors).toContain('features array must not be empty');
    });

    it('should reject non-object feature', () => {
      const errors = validator.validate({
        type: 'FeatureCollection',
        features: ['not an object'],
      });

      expect(errors).toContain('features[0] must be an object');
    });
  });
});
