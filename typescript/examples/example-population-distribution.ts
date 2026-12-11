/**
 * Phase 4c: Population Distributor Example
 *
 * Demonstrates how the PopulationDistributor service works
 * to distribute city population across classified buildings.
 */

import fs from 'fs';
import path from 'path';
import { City } from '../src/models/City';
import { BuildingClassifier } from '../src/services/BuildingClassifier';
import { PopulationDistributor } from '../src/services/PopulationDistributor';
import { generateStatistics } from '../src/services/population/statistics';
import type { CityExport } from '../src/types';

const SAMPLES_DIR = path.join(__dirname, '..', '..', 'data', 'samples');

const cities = [
  { file: 'underhill.json', name: 'Underhill', population: 5600 },
  { file: 'moonlight.json', name: 'Moonlight', population: 2000 },
  { file: 'greenway_wharf.json', name: 'Greenway Wharf', population: 1800 },
];

console.log('╔═══════════════════════════════════════════════════════════════════╗');
console.log('║          Phase 4c: Population Distribution Example                ║');
console.log('╚═══════════════════════════════════════════════════════════════════╝');
console.log('');

for (const cityInfo of cities) {
  console.log(`📍 City: ${cityInfo.name}`);
  console.log('──────────────────────────────────────────────────────────────────────');
  console.log('');

  // Load city
  const rawData = fs.readFileSync(path.join(SAMPLES_DIR, cityInfo.file), 'utf-8');
  const cityData: CityExport = JSON.parse(rawData);
  const city = new City(cityData);

  // Classify buildings
  const classifier = new BuildingClassifier(city, { seed: 12345 });
  const classifiedBuildings = classifier.classifyAllBuildings();

  // Distribute population
  const distributor = new PopulationDistributor(cityInfo.population, { seed: 12345 });
  const occupancies = distributor.distributePopulation(classifiedBuildings);
  const stats = generateStatistics(occupancies);

  // Display results
  console.log('📊 Distribution Results:');
  console.log(`   Total Population: ${stats.totalPopulation}`);
  console.log(`   Total Buildings Occupied: ${stats.occupiedBuildings} / ${stats.totalBuildings}`);
  console.log(`   Average Household Size: ${stats.householdStats.averageHouseholdSize}`);
  console.log(`   Total Households: ${stats.householdStats.totalHouseholds}`);
  console.log('');

  console.log('💰 Wealth Distribution:');
  console.log(
    `   • Noble:    ${stats.wealthDistribution.noble} (${Math.round((stats.wealthDistribution.noble / stats.totalPopulation) * 100)}%)`
  );
  console.log(
    `   • Merchant: ${stats.wealthDistribution.merchant} (${Math.round((stats.wealthDistribution.merchant / stats.totalPopulation) * 100)}%)`
  );
  console.log(
    `   • Craftsman: ${stats.wealthDistribution.craftsman} (${Math.round((stats.wealthDistribution.craftsman / stats.totalPopulation) * 100)}%)`
  );
  console.log(
    `   • Laborer:  ${stats.wealthDistribution.laborer} (${Math.round((stats.wealthDistribution.laborer / stats.totalPopulation) * 100)}%)`
  );
  console.log(
    `   • Poor:     ${stats.wealthDistribution.poor} (${Math.round((stats.wealthDistribution.poor / stats.totalPopulation) * 100)}%)`
  );
  console.log('');

  console.log('🏘️  Top Districts by Population:');
  const districtEntries = Object.entries(stats.byDistrict)
    .sort((a, b) => b[1].population - a[1].population)
    .slice(0, 5);

  for (const [districtId, districtStats] of districtEntries) {
    console.log(
      `   ${districtId}: ${districtStats.population} people in ${districtStats.buildings} buildings (avg ${districtStats.averagePerBuilding.toFixed(1)}/building)`
    );
  }
  console.log('');

  console.log('🏢 Buildings by Type (top 5):');
  const typeEntries = Object.entries(stats.byType)
    .sort((a, b) => (b[1]?.population ?? 0) - (a[1]?.population ?? 0))
    .slice(0, 5);

  for (const [type, typeStats] of typeEntries) {
    if (typeStats) {
      console.log(`   ${type}: ${typeStats.population} people in ${typeStats.buildings} buildings`);
    }
  }
  console.log('');

  console.log('👥 Household Size Distribution:');
  for (const dist of stats.householdStats.occupancyDistribution) {
    const percent = Math.round((dist.count / stats.householdStats.totalHouseholds) * 100);
    console.log(`   ${dist.range} people: ${dist.count} households (${percent}%)`);
  }
  console.log('');
}

console.log('╔═══════════════════════════════════════════════════════════════════╗');
console.log('║                 Deterministic Verification                         ║');
console.log('╚═══════════════════════════════════════════════════════════════════╝');
console.log('');

console.log('Running same distribution 3 times with seed=12345...');
console.log('');

const rawData = fs.readFileSync(path.join(SAMPLES_DIR, 'underhill.json'), 'utf-8');
const cityData: CityExport = JSON.parse(rawData);
const city = new City(cityData);

const results = [];
for (let i = 0; i < 3; i++) {
  const classifier = new BuildingClassifier(city, { seed: 12345 });
  const classifiedBuildings = classifier.classifyAllBuildings();
  const distributor = new PopulationDistributor(5600, { seed: 12345 });
  const occupancies = distributor.distributePopulation(classifiedBuildings);
  const stats = generateStatistics(occupancies);

  results.push({
    totalPopulation: stats.totalPopulation,
    noble: stats.wealthDistribution.noble,
    merchant: stats.wealthDistribution.merchant,
    craftsman: stats.wealthDistribution.craftsman,
    laborer: stats.wealthDistribution.laborer,
  });
}

console.log('Run 1:');
console.log(
  `  Total: ${results[0].totalPopulation}, Noble: ${results[0].noble}, Merchant: ${results[0].merchant}, Craftsman: ${results[0].craftsman}, Laborer: ${results[0].laborer}`
);
console.log('');
console.log('Run 2:');
console.log(
  `  Total: ${results[1].totalPopulation}, Noble: ${results[1].noble}, Merchant: ${results[1].merchant}, Craftsman: ${results[1].craftsman}, Laborer: ${results[1].laborer}`
);
console.log('');
console.log('Run 3:');
console.log(
  `  Total: ${results[2].totalPopulation}, Noble: ${results[2].noble}, Merchant: ${results[2].merchant}, Craftsman: ${results[2].craftsman}, Laborer: ${results[2].laborer}`
);
console.log('');

if (
  results[0].totalPopulation === results[1].totalPopulation &&
  results[1].totalPopulation === results[2].totalPopulation &&
  results[0].noble === results[1].noble &&
  results[1].noble === results[2].noble
) {
  console.log('✅ DETERMINISM VERIFIED: Same seed produces identical results');
} else {
  console.log('❌ DETERMINISM FAILED: Different results with same seed');
}

console.log('');
console.log('══════════════════════════════════════════════════════════════════════');
console.log('Example complete!');
