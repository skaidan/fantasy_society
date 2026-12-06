/**
 * Example: City-Enclaves Integration
 *
 * This example demonstrates how to:
 * 1. Load a city from Medieval Fantasy City Generator
 * 2. Analyze city size from boundary complexity
 * 3. Generate a single enclave sized according to the city
 * 4. Display all enclave details
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { City } from './src/models/City.ts';
import { CityEnclavesIntegration } from './src/services/CityEnclavesIntegration.ts';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Load the three sample cities
const samples = ['underhill.json', 'moonlight.json', 'greenway_wharf.json'];

console.log('=' .repeat(80));
console.log('CITY-ENCLAVES INTEGRATION: SINGLE ENCLAVE PER CITY');
console.log('=' .repeat(80));
console.log();

samples.forEach(sampleFile => {
  const cityPath = path.join(__dirname, 'samples', sampleFile);
  
  if (!fs.existsSync(cityPath)) {
    console.log(`⚠️  Sample file not found: ${sampleFile}`);
    return;
  }

  console.log(`📍 City: ${sampleFile}`);
  console.log('-'.repeat(80));

  try {
    // Load city data
    const cityData = JSON.parse(fs.readFileSync(cityPath, 'utf-8'));
    const city = new City(cityData);
    
    // Create integration service with fixed seed for consistency
    const cityName = sampleFile.replace('.json', '');
    const integration = new CityEnclavesIntegration(city, 42);
    
    // Generate city enclave
    const mapping = integration.generateCityEnclaves(cityName);
    
    // Display results
    console.log(`✓ City analyzed: ${mapping.cityName}`);
    console.log(`  - City Size: ${mapping.citySize.toUpperCase()}`);
    console.log(`  - Generated at: ${mapping.createdAt.toLocaleString()}`);
    console.log(`  - Seed: ${mapping.seed}`);
    console.log();
    
    // Display the enclave
    const enclave = mapping.enclave;
    console.log('ENCLAVE DETAILS:');
    console.log(`  Name: ${enclave.name}`);
    console.log(`  ID: ${enclave.id}`);
    console.log(`  Type: ${enclave.type}`);
    console.log(`  Population: ${enclave.population.toLocaleString()} inhabitants`);
    console.log(`  Description: ${enclave.description}`);
    console.log();
    
    console.log('CHARACTERISTICS:');
    console.log(`  Prosperity: ${enclave.features.prosperity.toUpperCase()}`);
    console.log(`  Culture: ${enclave.features.culture}`);
    console.log(`  Government: ${enclave.features.governmentType}`);
    console.log();
    
    console.log('FACILITIES:');
    const facilityNames = {
      hasMarket: 'Market',
      hasTemple: 'Temple',
      hasGuild: 'Guild Hall',
      hasInn: 'Inn/Tavern',
      hasGuard: 'Guard Post',
    };
    
    Object.entries(facilityNames).forEach(([key, name]) => {
      const hasIt = enclave.features[key as keyof typeof facilityNames];
      console.log(`  ${hasIt ? '✓' : '✗'} ${name}`);
    });
    
    console.log();
  } catch (error) {
    console.error(`✗ Error processing ${sampleFile}:`, (error as Error).message);
  }
  
  console.log();
});

console.log('=' .repeat(80));
console.log('Integration example complete!');
console.log('=' .repeat(80));

