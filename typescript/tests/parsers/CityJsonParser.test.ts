import { CityJsonParser, ParsingError, ValidationError } from '../../src/parsers/index';
import { readFileSync } from 'fs';
import { join } from 'path';

describe('CityJsonParser', () => {
  let parser: CityJsonParser;

  beforeEach(() => {
    parser = new CityJsonParser();
  });

  describe('parse - Valid JSON', () => {
    it('should parse valid city JSON successfully', () => {
      const validJson = JSON.stringify({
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
            id: 'building-1',
            type: 'Feature',
            geometry: {
              type: 'Point',
              coordinates: [0, 0],
            },
          },
        ],
      });

      const result = parser.parse(validJson);

      expect(result.type).toBe('FeatureCollection');
      expect(result.features).toHaveLength(2);
    });

    it('should parse city data with minimal fields', () => {
      const minimalJson = JSON.stringify({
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
      });

      const result = parser.parse(minimalJson);

      expect(result.type).toBe('FeatureCollection');
      expect(result.features).toHaveLength(1);
    });

    it('should parse multiple features correctly', () => {
      const multiFeatureJson = JSON.stringify({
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
          {
            id: 'roads',
            type: 'MultiLineString',
            coordinates: [],
          },
          {
            id: 'districts',
            type: 'GeometryCollection',
            geometries: [],
          },
        ],
      });

      const result = parser.parse(multiFeatureJson);

      expect(result.features).toHaveLength(4);
    });
  });

  describe('parse - Invalid JSON', () => {
    it('should throw ParsingError for invalid JSON syntax', () => {
      const invalidJson = '{invalid json}';

      expect(() => parser.parse(invalidJson)).toThrow(ParsingError);
    });

    it('should throw ParsingError with helpful message', () => {
      const invalidJson = '{broken}';

      expect(() => parser.parse(invalidJson)).toThrow(
        expect.objectContaining({
          name: 'ParsingError',
          message: expect.stringContaining('Invalid JSON'),
        })
      );
    });
  });

  describe('validate - ValidationError', () => {
    it('should throw ValidationError when metadata is missing', () => {
      const noMetadataJson = JSON.stringify({
        features: [],
      });

      expect(() => parser.parse(noMetadataJson)).toThrow(ValidationError);
    });

    it('should throw ValidationError when features is missing', () => {
      const noFeaturesJson = JSON.stringify({
        metadata: {
          name: 'Test',
          width: 100,
          height: 100,
        },
      });

      expect(() => parser.parse(noFeaturesJson)).toThrow(ValidationError);
    });

    it('should throw ValidationError when metadata.name is not a string', () => {
      const badNameJson = JSON.stringify({
        metadata: {
          name: 123,
          width: 100,
          height: 100,
        },
        features: [],
      });

      expect(() => parser.parse(badNameJson)).toThrow(ValidationError);
    });

    it('should throw ValidationError when dimensions are invalid', () => {
      const badDimensionsJson = JSON.stringify({
        metadata: {
          name: 'Test',
          width: -100,
          height: 0,
        },
        features: [],
      });

      expect(() => parser.parse(badDimensionsJson)).toThrow(ValidationError);
    });
  });

  describe('parseObject', () => {
    it('should parse object directly without JSON.parse', () => {
      const obj = {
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

      const result = parser.parseObject(obj);

      expect(result.type).toBe('FeatureCollection');
      expect(result.features).toHaveLength(1);
    });

    it('should validate when parsing objects', () => {
      const invalidObj = {
        type: 'InvalidType',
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

      expect(() => parser.parseObject(invalidObj)).toThrow(ValidationError);
    });
  });

  describe('Sample cities', () => {
    it('should parse greenway_wharf city successfully', () => {
      try {
        const filePath = join(__dirname, '../../../data/samples/greenway_wharf.json');
        const jsonContent = readFileSync(filePath, 'utf-8');
        const result = parser.parse(jsonContent);

        expect(result.features).toBeInstanceOf(Array);
        expect(result.features.length).toBeGreaterThan(0);
      } catch (error) {
        // Skip if sample file doesn't exist
        if (!(error instanceof Error) || !error.message.includes('ENOENT')) {
          throw error;
        }
      }
    });

    it('should parse moonlight city successfully', () => {
      try {
        const filePath = join(__dirname, '../../../data/samples/moonlight.json');
        const jsonContent = readFileSync(filePath, 'utf-8');
        const result = parser.parse(jsonContent);

        expect(result.features).toBeInstanceOf(Array);
        expect(result.features.length).toBeGreaterThan(0);
      } catch (error) {
        // Skip if sample file doesn't exist
        if (!(error instanceof Error) || !error.message.includes('ENOENT')) {
          throw error;
        }
      }
    });

    it('should parse underhill city successfully', () => {
      try {
        const filePath = join(__dirname, '../../../data/samples/underhill.json');
        const jsonContent = readFileSync(filePath, 'utf-8');
        const result = parser.parse(jsonContent);

        expect(result.features).toBeInstanceOf(Array);
        expect(result.features.length).toBeGreaterThan(0);
      } catch (error) {
        // Skip if sample file doesn't exist
        if (!(error instanceof Error) || !error.message.includes('ENOENT')) {
          throw error;
        }
      }
    });
  });
});
