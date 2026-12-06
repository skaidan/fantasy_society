/**
 * Example: Generate Trading Posts using the Enclave System
 */

import { generateTradingPost, TradingPostGenerator } from './src/enclaves/index.js';

console.log('='.repeat(80));
console.log('ENCLAVE GENERATION SYSTEM - TRADING POST EXAMPLE');
console.log('='.repeat(80));
console.log();

// Example 1: Generate a single trading post
console.log('📍 EXAMPLE 1: Single Trading Post (Random Seed)');
console.log('-'.repeat(80));
const post1 = generateTradingPost();
console.log(JSON.stringify(post1, null, 2));
console.log();

// Example 2: Generate with seeded RNG for reproducibility
console.log('📍 EXAMPLE 2: Trading Post with Seed #42 (Reproducible)');
console.log('-'.repeat(80));
const post2 = generateTradingPost(42);
console.log(JSON.stringify(post2, null, 2));
console.log();

// Example 3: Generate multiple trading posts
console.log('📍 EXAMPLE 3: Multiple Trading Posts');
console.log('-'.repeat(80));
const generator = new TradingPostGenerator(123);
const posts = generator.generateMultiple(3, { name: 'Waystation' });

posts.forEach((post, index) => {
  console.log(`\nPost ${index + 1}: ${post.name}`);
  console.log(`  Type: ${post.type}`);
  console.log(`  Population: ~${post.estimatedPopulation} inhabitants`);
  console.log(`  Age: ${post.age} (${post.ageRoll})`);
  console.log(`  Condition: ${post.condition} (${post.conditionRoll})`);
  console.log(`  Leadership: ${post.leadership}`);
  console.log(`  Crime Rate: ${post.crimeRate}`);
  console.log(`  Shops: ${post.shops.length}`);
  console.log(`  Services: ${post.services.length}`);
  console.log(`  Modifiers Applied:`);
  console.log(`    - Crime: ${post.rolls['crime_rate_raw']}`);
});

console.log();
console.log('='.repeat(80));
console.log('✅ Enclave generation system is working!');
console.log('='.repeat(80));
