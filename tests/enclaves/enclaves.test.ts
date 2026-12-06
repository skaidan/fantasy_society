/**
 * Tests for Enclave Generation System
 */

import { describe, it, expect, beforeEach } from '@jest/globals';
import { DiceRoller, ModifierStack, EnclaveLookupTable } from '../../src/enclaves/dice';
import { TradingPostGenerator } from '../../src/enclaves/trading-post-generator';
import { TRADING_POST_TABLES } from '../../src/enclaves/tables-trading-post';
import { Settlement } from '../../src/enclaves/types';

describe('Enclave Generation System', () => {
  describe('DiceRoller', () => {
    let roller: DiceRoller;

    beforeEach(() => {
      roller = new DiceRoller(42);
    });

    it('should roll a standard d20', () => {
      const roll = roller.rollD20();
      expect(roll).toBeGreaterThanOrEqual(1);
      expect(roll).toBeLessThanOrEqual(20);
    });

    it('should roll a standard d6', () => {
      const roll = roller.rollD6();
      expect(roll).toBeGreaterThanOrEqual(1);
      expect(roll).toBeLessThanOrEqual(6);
    });

    it('should parse and roll dice notation', () => {
      const roll = roller.rollDiceNotation('2d6+3');
      expect(roll).toBeGreaterThanOrEqual(5); // 2*1+3
      expect(roll).toBeLessThanOrEqual(15); // 2*6+3
    });

    it('should be reproducible with same seed', () => {
      const roller1 = new DiceRoller(42);
      const roller2 = new DiceRoller(42);

      const rolls1 = [roller1.rollD20(), roller1.rollD20(), roller1.rollD20()];
      const rolls2 = [roller2.rollD20(), roller2.rollD20(), roller2.rollD20()];

      expect(rolls1).toEqual(rolls2);
    });

    it('should produce different results with different seeds', () => {
      const roller1 = new DiceRoller(42);
      const roller2 = new DiceRoller(123);

      const roll1 = roller1.rollD20();
      const roll2 = roller2.rollD20();

      expect(roll1).not.toEqual(roll2);
    });
  });

  describe('ModifierStack', () => {
    let modifiers: ModifierStack;

    beforeEach(() => {
      modifiers = new ModifierStack();
    });

    it('should add modifiers', () => {
      modifiers.addModifier('test_field', 5);
      expect(modifiers.getModifier('test_field')).toBe(5);
    });

    it('should accumulate modifiers', () => {
      modifiers.addModifier('test_field', 5);
      modifiers.addModifier('test_field', 3);
      expect(modifiers.getModifier('test_field')).toBe(8);
    });

    it('should track history', () => {
      modifiers.addModifier('test', 5);
      modifiers.addModifier('test', 3);
      const history = modifiers.getHistory('test');
      expect(history).toEqual([5, 8]);
    });

    it('should clear all modifiers', () => {
      modifiers.addModifier('field1', 5);
      modifiers.addModifier('field2', 3);
      modifiers.clear();
      expect(modifiers.getModifier('field1')).toBe(0);
      expect(modifiers.getModifier('field2')).toBe(0);
    });
  });

  describe('EnclaveLookupTable', () => {
    let table: EnclaveLookupTable;

    beforeEach(() => {
      table = TRADING_POST_TABLES.age;
    });

    it('should lookup by roll', () => {
      const result = table.lookup(5);
      expect(result).toBeDefined();
      expect(result.range[0]).toBeLessThanOrEqual(5);
      expect(result.range[1]).toBeGreaterThanOrEqual(5);
    });

    it('should throw on invalid roll', () => {
      expect(() => table.lookup(999)).toThrow();
    });

    it('should clamp rolls to valid range', () => {
      const clamped = table.clampRoll(-10);
      expect(clamped).toBe(1);

      const clamped2 = table.clampRoll(999);
      expect(clamped2).toBe(20);
    });

    it('should get max roll', () => {
      expect(table.getMaxRoll()).toBe(20);
    });

    it('should get min roll', () => {
      expect(table.getMinRoll()).toBe(1);
    });
  });

  describe('TradingPostGenerator', () => {
    let generator: TradingPostGenerator;

    beforeEach(() => {
      generator = new TradingPostGenerator(42);
    });

    it('should generate a trading post', () => {
      const settlement = generator.generate();
      expect(settlement).toBeDefined();
      expect(settlement.name).toBeDefined();
      expect(settlement.type).toBe('trading_post');
    });

    it('should have basic information', () => {
      const settlement = generator.generate();
      expect(settlement.origin).toBeDefined();
      expect(settlement.age).toBeDefined();
      expect(settlement.condition).toBeDefined();
      expect(settlement.size).toBeDefined();
    });

    it('should have community information', () => {
      const settlement = generator.generate();
      expect(settlement.leadership).toBeDefined();
      expect(settlement.lawEnforcement).toBeDefined();
      expect(settlement.crimeRate).toBeDefined();
      expect(settlement.wealthLevel).toBeDefined();
    });

    it('should have places of interest', () => {
      const settlement = generator.generate();
      expect(settlement.shops).toBeDefined();
      expect(settlement.shops.length).toBeGreaterThan(0);
      expect(settlement.services).toBeDefined();
      expect(settlement.services.length).toBeGreaterThan(0);
    });

    it('should include default establishments', () => {
      const settlement = generator.generate();
      const hasInn = settlement.services.some((s: string) => s.includes('Inn'));
      const hasBazaar = settlement.shops.some((s: string) => s.includes('Bazaar'));
      expect(hasInn).toBe(true);
      expect(hasBazaar).toBe(true);
    });

    it('should estimate population', () => {
      const settlement = generator.generate();
      expect(settlement.estimatedPopulation).toBeGreaterThan(0);
      expect(settlement.estimatedPopulation).toBeLessThan(2000);
    });

    it('should be reproducible with same seed', () => {
      const gen1 = new TradingPostGenerator(42);
      const gen2 = new TradingPostGenerator(42);

      const settlement1 = gen1.generate();
      const settlement2 = gen2.generate();

      expect(settlement1.ageRoll).toBe(settlement2.ageRoll);
      expect(settlement1.conditionRoll).toBe(settlement2.conditionRoll);
      expect(settlement1.wealthRoll).toBe(settlement2.wealthRoll);
    });

    it('should generate multiple settlements', () => {
      const settlements = generator.generateMultiple(5);
      expect(settlements).toHaveLength(5);
      settlements.forEach((s: Settlement) => {
        expect(s.type).toBe('trading_post');
      });
    });
  });
});
