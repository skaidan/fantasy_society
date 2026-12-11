import type { CityExport } from '../types/city.types';
import { CityValidator } from '../validators/index';

/**
 * Parse city JSON data with validation
 */
export class CityJsonParser {
  private validator: CityValidator;

  constructor() {
    this.validator = new CityValidator();
  }

  /**
   * Parse JSON string to CityExport object
   */
  parse(jsonString: string): CityExport {
    let data: unknown;

    try {
      data = JSON.parse(jsonString);
    } catch (error) {
      throw new ParsingError(
        `Invalid JSON: ${error instanceof Error ? error.message : 'Unknown error'}`
      );
    }

    return this.validate(data);
  }

  /**
   * Parse JSON object to CityExport object
   */
  parseObject(data: unknown): CityExport {
    return this.validate(data);
  }

  /**
   * Validate and return CityExport object
   */
  private validate(data: unknown): CityExport {
    const errors = this.validator.validate(data);

    if (errors.length > 0) {
      throw new ValidationError(`Validation failed: ${errors.join('; ')}`);
    }

    return data as CityExport;
  }
}

/**
 * Custom error for parsing errors
 */
export class ParsingError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'ParsingError';
  }
}

/**
 * Custom error for validation errors
 */
export class ValidationError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'ValidationError';
  }
}
