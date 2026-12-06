/**
 * Dice and table lookup utilities for enclave generation
 */

import { createSeededRandom } from '../utils/random';

export class DiceRoller {
  private random: () => number;

  constructor(seed?: number) {
    this.random = createSeededRandom(seed);
  }

  /**
   * Roll a d-sided die
   */
  rollDie(sides: number): number {
    if (sides <= 0) {
      throw new Error(`Invalid die size: ${sides}`);
    }
    return Math.floor(this.random() * sides) + 1;
  }

  /**
   * Parse and roll dice notation (e.g., "2d6", "1d20+3")
   */
  rollDiceNotation(notation: string): number {
    const match = notation.match(/^(\d+)d(\d+)(?:([+-]\d+))?$/);
    if (!match) {
      throw new Error(`Invalid dice notation: ${notation}`);
    }

    const count = parseInt(match[1], 10);
    const sides = parseInt(match[2], 10);
    const modifier = match[3] ? parseInt(match[3], 10) : 0;

    let total = 0;
    for (let i = 0; i < count; i++) {
      total += this.rollDie(sides);
    }

    return total + modifier;
  }

  /**
   * Roll a standard d20
   */
  rollD20(): number {
    return this.rollDie(20);
  }

  /**
   * Roll a standard d6
   */
  rollD6(): number {
    return this.rollDie(6);
  }

  /**
   * Roll a standard d8
   */
  rollD8(): number {
    return this.rollDie(8);
  }

  /**
   * Roll a standard d10
   */
  rollD10(): number {
    return this.rollDie(10);
  }

  /**
   * Roll a standard d100 (percentile)
   */
  rollD100(): number {
    return this.rollDie(100);
  }
}

/**
 * Table row representation
 */
export interface TableRow {
  range: [number, number];
  value: string;
  description: string;
  modifiers?: Record<string, number>;
  freeItem?: string;
  diceRoll?: string; // For rows that require additional rolls
}

/**
 * Complete table with lookup capability
 */
export class EnclaveLookupTable {
  name: string;
  dice: string;
  rows: TableRow[];

  constructor(name: string, dice: string, rows: TableRow[]) {
    this.name = name;
    this.dice = dice;
    this.rows = rows;
  }

  /**
   * Look up a value in the table by rolling dice
   */
  lookup(roll: number): TableRow {
    const result = this.rows.find((row) => roll >= row.range[0] && roll <= row.range[1]);
    if (!result) {
      throw new Error(`No result found for roll ${roll} in table "${this.name}"`);
    }
    return result;
  }

  /**
   * Get a random entry in the table
   */
  random(roller: DiceRoller): TableRow {
    const sides = parseInt(this.dice.substring(1), 10);
    const roll = roller.rollDie(sides);
    return this.lookup(roll);
  }

  /**
   * Get max roll for this table
   */
  getMaxRoll(): number {
    const sides = parseInt(this.dice.substring(1), 10);
    return sides;
  }

  /**
   * Get min roll for this table
   */
  getMinRoll(): number {
    return 1;
  }

  /**
   * Clamp a roll to valid range
   */
  clampRoll(roll: number): number {
    return Math.max(this.getMinRoll(), Math.min(roll, this.getMaxRoll()));
  }
}

/**
 * Modifier handler - applies cascading modifiers to future rolls
 */
export class ModifierStack {
  private modifiers: Map<string, number> = new Map();
  private history: Map<string, number[]> = new Map();

  /**
   * Add a modifier for a field
   */
  addModifier(field: string, value: number): void {
    const current = this.modifiers.get(field) ?? 0;
    const newValue = current + value;
    this.modifiers.set(field, newValue);

    // Track history
    if (!this.history.has(field)) {
      this.history.set(field, []);
    }
    this.history.get(field)!.push(newValue);
  }

  /**
   * Get the total modifier for a field
   */
  getModifier(field: string): number {
    return this.modifiers.get(field) ?? 0;
  }

  /**
   * Apply modifiers to a roll
   */
  applyModifiers(roll: number, field: string, table: EnclaveLookupTable): number {
    const modifier = this.getModifier(field);
    const modified = roll + modifier;
    return table.clampRoll(modified);
  }

  /**
   * Clear all modifiers
   */
  clear(): void {
    this.modifiers.clear();
    this.history.clear();
  }

  /**
   * Get all current modifiers
   */
  getAll(): Record<string, number> {
    return Object.fromEntries(this.modifiers);
  }

  /**
   * Get modifier history for debugging
   */
  getHistory(field: string): number[] {
    return this.history.get(field) ?? [];
  }
}

/**
 * Result of a table lookup with modifiers
 */
export interface TableLookupResult {
  roll: number;
  modifiedRoll: number;
  modifier: number;
  result: TableRow;
  description: string;
  appliedModifiers: Record<string, number>;
}

/**
 * Process a table lookup with modifier support
 */
export function processTableLookup(
  roll: number,
  table: EnclaveLookupTable,
  modifierStack: ModifierStack,
  fieldName: string
): TableLookupResult {
  const modifier = modifierStack.getModifier(fieldName);
  const modifiedRoll = table.clampRoll(roll + modifier);
  const result = table.lookup(modifiedRoll);

  // Apply any modifiers from this result to the stack
  if (result.modifiers) {
    Object.entries(result.modifiers).forEach(([field, value]) => {
      modifierStack.addModifier(field, value);
    });
  }

  return {
    roll,
    modifiedRoll,
    modifier,
    result,
    description: result.description,
    appliedModifiers: modifierStack.getAll(),
  };
}
