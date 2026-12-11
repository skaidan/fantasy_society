/**
 * Example: Building Classification
 *
 * Demonstrates Phase 4b: Classifying buildings by type
 * Shows how the BuildingClassifier assigns types to buildings
 * in a city based on district characteristics.
 */

import * as fs from 'fs';
import * as path from 'path';
import { City } from '../src/models/City';
import { BuildingClassifier } from '../src/services/BuildingClassifier';
import type { BuildingType } from '../src/types/city-config.types';

function formatPercentage(value: number): string {
  return value.toFixed(2) + '%';
}

function runExample(): void {
  const sampleCities = ['underhill.json', 'moonlight.json', 'greenway_wharf.json'];
  const seed = 42;

  console.log('\n╔═══════════════════════════════════════════════════════════════════╗');
  console.log('║          Phase 4b: Building Classification Example                  ║');
  console.log('╚═══════════════════════════════════════════════════════════════════╝\n');

  for (const cityFile of sampleCities) {
    const samplePath = path.join(__dirname, '..', '..', 'data', 'samples', cityFile);

    if (!fs.existsSync(samplePath)) {
      console.log(`⚠️  Sample file not found: ${cityFile}`);
      continue;
    }

    console.log(`📍 City: ${cityFile}`);
    console.log('─'.repeat(70));

    const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));
    const city = new City(cityData);
    const classifier = new BuildingClassifier(city, { seed: seed });

    // Classify buildings
    const classifiedBuildings = classifier.classifyAllBuildings();
    const report = classifier.getClassificationReport(classifiedBuildings);

    console.log(`\n📊 Classification Results:`);
    console.log(`   Total Buildings: ${report.totalBuildings}`);
    console.log(`\n   By Type:`);

    const sortedTypes = Object.entries(report.byType)
      .filter(([, count]) => count > 0)
      .sort((a, b) => b[1] - a[1]);

    for (const [type, count] of sortedTypes) {
      const pct = report.byPercentage[type as BuildingType];
      console.log(`   • ${type.padEnd(25)} ${String(count).padStart(6)} (${pct.padStart(6)})`);
    }

    console.log(`\n   By District: ${Object.keys(report.byDistrict).length} districts`);

    // Show first 3 districts
    const districtEntries = Object.entries(report.byDistrict).slice(0, 3);
    for (const [districtId, breakdown] of districtEntries) {
      const total = Object.values(breakdown as Record<string, number>).reduce(
        (a: number, b: number) => a + b,
        0
      );
      console.log(`\n   ${districtId}:`);

      const sortedDistrict = Object.entries(breakdown as Record<string, number>)
        .filter(([, count]) => count > 0)
        .sort((a, b) => b[1] - a[1]);

      for (const [type, count] of sortedDistrict.slice(0, 5)) {
        const pct = formatPercentage((count / total) * 100);
        console.log(`     • ${type.padEnd(20)} ${String(count).padStart(4)} (${pct.padStart(6)})`);
      }

      if (sortedDistrict.length > 5) {
        console.log(`     ... and ${sortedDistrict.length - 5} more types`);
      }
    }

    if (Object.keys(report.byDistrict).length > 3) {
      console.log(`   ... and ${Object.keys(report.byDistrict).length - 3} more districts`);
    }

    console.log('\n');
  }

  // Demonstrate determinism
  console.log('╔═══════════════════════════════════════════════════════════════════╗');
  console.log('║                    Deterministic Verification                      ║');
  console.log('╚═══════════════════════════════════════════════════════════════════╝\n');

  const samplePath = path.join(__dirname, '..', '..', 'data', 'samples', 'underhill.json');
  const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));

  console.log('Running same classification 3 times with seed=12345...\n');

  const results = [];
  for (let i = 0; i < 3; i++) {
    const city = new City(cityData);
    const classifier = new BuildingClassifier(city, { seed: 12345 });
    const buildings = classifier.classifyAllBuildings();
    const stats = classifier.getClassificationStats(buildings);
    results.push(stats);

    console.log(`Run ${i + 1}:`);
    console.log(`  Noble Estates:        ${stats.noble_estate}`);
    console.log(`  Merchant Houses:      ${stats.merchant_house}`);
    console.log(`  Craftsman Workshops:  ${stats.craftsman_workshop}`);
    console.log(`  Common Houses:        ${stats.common_house}`);
    console.log();
  }

  // Verify determinism
  const allIdentical =
    results[0].noble_estate === results[1].noble_estate &&
    results[1].noble_estate === results[2].noble_estate &&
    results[0].merchant_house === results[1].merchant_house &&
    results[1].merchant_house === results[2].merchant_house &&
    results[0].craftsman_workshop === results[1].craftsman_workshop &&
    results[1].craftsman_workshop === results[2].craftsman_workshop &&
    results[0].common_house === results[1].common_house &&
    results[1].common_house === results[2].common_house;

  if (allIdentical) {
    console.log('✅ DETERMINISM VERIFIED: Same seed produces identical results\n');
  } else {
    console.log('❌ DETERMINISM FAILED: Results differ across runs\n');
  }

  // Demonstrate different seeds
  console.log('╔═══════════════════════════════════════════════════════════════════╗');
  console.log('║                   Different Seeds Verification                     ║');
  console.log('╚═══════════════════════════════════════════════════════════════════╝\n');

  console.log('Running same city with 3 different seeds...\n');

  const seeds = [1, 2, 3];
  const seedResults = [];

  for (const s of seeds) {
    const city = new City(cityData);
    const classifier = new BuildingClassifier(city, { seed: s });
    const buildings = classifier.classifyAllBuildings();
    const stats = classifier.getClassificationStats(buildings);
    seedResults.push(stats);

    console.log(`Seed ${s}:`);
    console.log(`  Noble Estates:        ${stats.noble_estate}`);
    console.log(`  Merchant Houses:      ${stats.merchant_house}`);
    console.log(`  Craftsman Workshops:  ${stats.craftsman_workshop}`);
    console.log(`  Common Houses:        ${stats.common_house}`);
    console.log();
  }

  // Check variation
  const allDifferent =
    seedResults[0].noble_estate !== seedResults[1].noble_estate ||
    seedResults[1].noble_estate !== seedResults[2].noble_estate;

  if (allDifferent) {
    console.log('✅ VARIATION VERIFIED: Different seeds produce different results\n');
  } else {
    console.log('⚠️  NO VARIATION: Different seeds produced same results\n');
  }

  console.log('═'.repeat(70));
  console.log('Example complete!\n');
}

runExample();
