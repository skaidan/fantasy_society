/**
 * Example: City-Enclaves Integration
 *
 * This example demonstrates how to:
 * 1. Load a city from Medieval Fantasy City Generator
 * 2. Generate enclaves for that city
 * 3. Distribute population among enclaves
 * 4. Display the results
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

console.log('=' .repeat(70));
console.log('CITY-ENCLAVES INTEGRATION EXAMPLE');
console.log('=' .repeat(70));
console.log();

samples.forEach(sampleFile => {
  const cityPath = path.join(__dirname, 'samples', sampleFile);
  
  if (!fs.existsSync(cityPath)) {
    console.log(`⚠️  Sample file not found: ${sampleFile}`);
    return;
  }

  console.log(`📍 Loading city: ${sampleFile}`);
  console.log('-'.repeat(70));

  try {
    // Load city data
    const cityData = JSON.parse(fs.readFileSync(cityPath, 'utf-8'));
    const city = new City(cityData);
    
    // Create integration service
    const cityName = sampleFile.replace('.json', '');
    const integration = new CityEnclavesIntegration(city, 42);
    
    // Generate city enclaves
    const mapping = integration.generateCityEnclaves(cityName);
    
    // Display results
    console.log(`✓ City: ${mapping.cityName}`);
    console.log(`  - Total Population: ${mapping.totalPopulation.toLocaleString()}`);
    console.log(`  - Total Enclaves: ${mapping.enclaves.length}`);
    console.log(`  - Generated at: ${mapping.createdAt.toLocaleString()}`);
    console.log(`  - Seed: ${mapping.seed}`);
    console.log();
    
    // Display enclaves
    console.log('ENCLAVES:');
    mapping.enclaves.forEach((enclave, index) => {
      const populationPercent = ((enclave.population / mapping.totalPopulation) * 100).toFixed(1);
      console.log(`\n  ${index + 1}. ${enclave.name}`);
      console.log(`     ID: ${enclave.id}`);
      console.log(`     Type: ${enclave.type}`);
      console.log(`     Population: ${enclave.population} (${populationPercent}%)`);
      console.log(`     Prosperity: ${enclave.features.prosperity}`);
      console.log(`     Culture: ${enclave.features.culture}`);
      console.log(`     Government: ${enclave.features.governmentType}`);
      console.log(`     Features:`);
      console.log(`       - Market: ${enclave.features.hasMarket ? '✓' : '✗'}`);
      console.log(`       - Temple: ${enclave.features.hasTemple ? '✓' : '✗'}`);
      console.log(`       - Guild: ${enclave.features.hasGuild ? '✓' : '✗'}`);
      console.log(`       - Inn: ${enclave.features.hasInn ? '✓' : '✗'}`);
      console.log(`       - Guard: ${enclave.features.hasGuard ? '✓' : '✗'}`);
      
      if (enclave.connections.length > 0) {
        const connectionNames = enclave.connections
          .map(connId => mapping.enclaves.find(e => e.id === connId)?.name || 'Unknown')
          .join(', ');
        console.log(`     Connected to: ${connectionNames}`);
      }
    });
    
    console.log();
  } catch (error) {
    console.error(`✗ Error processing ${sampleFile}:`, error.message);
  }
  
  console.log();
});

console.log('=' .repeat(70));
console.log('Integration example complete!');
console.log('=' .repeat(70));
