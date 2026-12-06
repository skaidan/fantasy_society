/**
 * Enclave lookup tables from "Enclaves Espectaculares" (Nord Games)
 * This file contains all the dice tables for generating Trading Posts
 */

import { EnclaveLookupTable } from './dice';

/**
 * TRADING POST TABLES
 * ==================
 * Step 1: Basic Information
 */

export const TRADING_POST_ORIGIN = new EnclaveLookupTable('Origin (d8)', 'd8', [
  {
    range: [1, 1],
    value: 'Accidental',
    description:
      'The trading post was created by accident, e.g., after a caravan breakdown. Measures taken to remedy the accident eventually led to the trading post.',
  },
  {
    range: [2, 2],
    value: 'Commercial Venture',
    description: 'A wealthy entrepreneur decided to establish a trading post.',
  },
  {
    range: [3, 3],
    value: 'Crossroads',
    description: 'The trading post is at the intersection of several major trade routes.',
  },
  {
    range: [4, 4],
    value: 'Military Post',
    description:
      'The trading post was built on the ruins of an ancient fortress or watchtower.',
  },
  {
    range: [5, 5],
    value: 'Neutral Ground',
    description: 'The trading post is established in a neutral zone where armies can purchase supplies.',
  },
  {
    range: [6, 6],
    value: 'Native',
    description: 'A local person founded the trading post after recognizing commercial potential.',
  },
  {
    range: [7, 7],
    value: 'Rest Stop',
    description:
      'Originally a large house offering overnight stays. It evolved as lodging demand grew.',
  },
  {
    range: [8, 8],
    value: 'Nature Expert',
    description:
      'Founded by a trapper, hunter, or guide who established a camp to assist travelers.',
  },
]);

export const TRADING_POST_AGE = new EnclaveLookupTable('Age (d20)', 'd20', [
  {
    range: [1, 3],
    value: 'Recent',
    description: 'The trading post was established less than a year ago.',
    modifiers: { visitor_flow: -1 },
  },
  {
    range: [4, 8],
    value: 'Established',
    description: 'The trading post has been open for at least a couple of years.',
    modifiers: { visitor_flow: 0 },
  },
  {
    range: [9, 13],
    value: 'Long-lived',
    description: 'The trading post was built decades ago.',
    modifiers: { visitor_flow: 1 },
  },
  {
    range: [14, 17],
    value: 'Old',
    description: 'The trading post was built about a hundred years ago.',
    modifiers: { visitor_flow: 2 },
  },
  {
    range: [18, 19],
    value: 'Ancient',
    description: 'The trading post was built centuries ago.',
    modifiers: { visitor_flow: 3 },
  },
  {
    range: [20, 20],
    value: 'Unknown',
    description: 'No one knows how long this trading post has been open.',
    modifiers: { visitor_flow: 4 },
  },
]);

export const TRADING_POST_SPECIALTY = new EnclaveLookupTable('Specialty (d6)', 'd6', [
  {
    range: [1, 1],
    value: 'Unusual Shipping',
    description: 'Known for its unique and effective methods of transporting goods.',
  },
  {
    range: [2, 2],
    value: 'Food & Beverage',
    description: 'Famous for exceptional meals or a great selection of quality drinks.',
  },
  {
    range: [3, 3],
    value: 'Hospitality',
    description: 'The main inn is of high quality with excellent service and comfortable rooms.',
    modifiers: { inn_quality: 1 },
  },
  {
    range: [4, 4],
    value: 'Information',
    description:
      'Famous for being a good source of information - rumors, news, and interesting details.',
  },
  {
    range: [5, 5],
    value: 'Connections',
    description: 'Famous for people who know how to find things and make connections.',
  },
  {
    range: [6, 6],
    value: 'Unscrupulous Contractors',
    description:
      'Famous for people who can do anything for enough money. Free mercenary service location.',
    freeItem: 'Service: Mercenaries (roll 1d10)',
  },
]);

export const TRADING_POST_VISITOR_FLOW = new EnclaveLookupTable(
  'Visitor Flow (d20)',
  'd20',
  [
    {
      range: [1, 2],
      value: 'Desert',
      description: 'No one seems to visit this place.',
      modifiers: { size: 0, crime: 2 },
    },
    {
      range: [3, 6],
      value: 'Groups',
      description: 'Visitors are rare, but there may be some nearby.',
      modifiers: { size: 1, crime: 1 },
    },
    {
      range: [7, 14],
      value: 'Clusters',
      description: 'New visitors can usually be seen almost every day.',
      modifiers: { size: 2, crime: 0 },
    },
    {
      range: [15, 18],
      value: 'Crowds',
      description: 'Many new faces frequently visible.',
      modifiers: { size: 3, crime: -1 },
    },
    {
      range: [19, 20],
      value: 'Masses',
      description: 'New people everywhere, coming and going at all hours.',
      modifiers: { size: 4, crime: -2 },
    },
  ]
);

export const TRADING_POST_CONDITION = new EnclaveLookupTable('Condition (d20)', 'd20', [
  {
    range: [1, 3],
    value: 'Pristine',
    description: 'Well-maintained, freshly painted, with clear paths.',
    modifiers: { wealth: 6 },
  },
  {
    range: [4, 8],
    value: 'Good',
    description: 'Well-maintained and in good condition.',
    modifiers: { wealth: 3 },
  },
  {
    range: [9, 13],
    value: 'Worn',
    description: 'Shows signs of age and use.',
    modifiers: { wealth: 0 },
  },
  {
    range: [14, 18],
    value: 'Poor',
    description: 'Poorly maintained with visible deterioration.',
    modifiers: { wealth: -3 },
  },
  {
    range: [19, 20],
    value: 'Ruin',
    description: 'Dirty and on the verge of collapse.',
    modifiers: { wealth: -6 },
  },
]);

export const TRADING_POST_SIZE = new EnclaveLookupTable('Size (d20)', 'd20', [
  {
    range: [1, 3],
    value: 'Tiny',
    description: 'A very small settlement with minimal structures.',
  },
  {
    range: [4, 7],
    value: 'Minute',
    description: 'A small settlement with just a few buildings.',
  },
  {
    range: [8, 11],
    value: 'Small',
    description: 'A modest settlement with several key establishments.',
  },
  {
    range: [12, 15],
    value: 'Medium',
    description: 'A moderate settlement with diverse structures.',
  },
  {
    range: [16, 18],
    value: 'Large',
    description: 'A substantial settlement with many buildings.',
  },
  {
    range: [19, 20],
    value: 'Huge',
    description: 'A very large settlement with extensive development.',
  },
]);

/**
 * Step 2: Community
 */

export const TRADING_POST_POPULATION_DENSITY = new EnclaveLookupTable(
  'Population Density (d20)',
  'd20',
  [
    {
      range: [1, 2],
      value: 'Deserted',
      description: 'Many empty buildings and businesses.',
      modifiers: { crime: 2 },
    },
    {
      range: [3, 6],
      value: 'Solitary',
      description: 'Some empty buildings and businesses.',
      modifiers: { crime: 1 },
    },
    {
      range: [7, 14],
      value: 'Balanced',
      description: 'Buildings and businesses have appropriate populations.',
      modifiers: { crime: 0 },
    },
    {
      range: [15, 18],
      value: 'Crowded',
      description: 'Difficult to move; buildings usually full.',
      modifiers: { crime: -1 },
    },
    {
      range: [19, 20],
      value: 'Overwhelming',
      description: 'Packed with people; makeshift settlements around edges.',
      modifiers: { crime: -2 },
    },
  ]
);

export const TRADING_POST_LEADERSHIP = new EnclaveLookupTable('Leadership (d20)', 'd20', [
  {
    range: [1, 1],
    value: 'No Leader',
    description: 'Functions without a leader - could cause unresolved disputes.',
  },
  {
    range: [2, 4],
    value: 'Hereditary',
    description: 'An unelected leader rules due to lineage.',
  },
  {
    range: [5, 7],
    value: 'Merchant Prince',
    description: 'The richest merchant leads the settlement.',
  },
  {
    range: [8, 10],
    value: 'Criminal/Underworld',
    description: 'A criminal or gang controls the settlement, openly or secretly.',
  },
  {
    range: [11, 13],
    value: 'Oligarchy',
    description: 'A few individuals collectively control the settlement.',
    diceRoll: '1d4',
  },
  {
    range: [14, 16],
    value: 'Local Council',
    description: 'Prominent community members are elected to collectively lead.',
  },
  {
    range: [17, 19],
    value: 'Elected Leader',
    description: 'Inhabitants democratically voted for the current leader.',
  },
  {
    range: [20, 20],
    value: 'Anarcho-syndicalist Commune',
    description: 'Residents take turns leading each week.',
  },
]);

export const TRADING_POST_LAW_ENFORCEMENT = new EnclaveLookupTable(
  'Law Enforcement (d20)',
  'd20',
  [
    {
      range: [1, 2],
      value: 'None',
      description:
        'No organized law enforcement. Good until problems arise, could get out of hand.',
      modifiers: { crime: -8 },
    },
    {
      range: [3, 6],
      value: 'Sheriff',
      description: 'A sheriff and assistant maintain order.',
      modifiers: { crime: -4 },
    },
    {
      range: [7, 14],
      value: 'Small Guard',
      description: 'Sheriff, assistant, and volunteers form a symbolic guard.',
      modifiers: { crime: 0 },
    },
    {
      range: [15, 18],
      value: 'Well-equipped',
      description: 'Law enforcement is very visible.',
      modifiers: { crime: 4 },
    },
    {
      range: [19, 20],
      value: 'Overwhelming Presence',
      description: 'Law enforcement is always visible in public spaces.',
      modifiers: { crime: 8 },
    },
  ]
);

export const TRADING_POST_WEALTH = new EnclaveLookupTable(
  'Wealth of Population (d20)',
  'd20',
  [
    {
      range: [1, 2],
      value: 'No Resources',
      description: 'Population lacks basic resources to survive.',
      modifiers: { crime: -4, quality: -2 },
    },
    {
      range: [3, 6],
      value: 'Impoverished',
      description: 'About half the population struggles to survive.',
      modifiers: { crime: -2, quality: -1 },
    },
    {
      range: [7, 14],
      value: 'Average',
      description: 'Population has enough for a modest life.',
      modifiers: { crime: 0, quality: 0 },
    },
    {
      range: [15, 17],
      value: 'Prosperous',
      description: 'Population lives well with some living comfortably.',
      modifiers: { crime: -1, quality: 0 },
    },
    {
      range: [18, 19],
      value: 'Wealthy',
      description: 'Almost all live comfortably, many live very well.',
      modifiers: { crime: -2, quality: 2 },
    },
    {
      range: [20, 20],
      value: 'Rich',
      description: 'Almost all live comfortably, significant population in luxury.',
      modifiers: { crime: -4, quality: 3 },
    },
  ]
);

export const TRADING_POST_CRIME_RATE = new EnclaveLookupTable('Crime Rate (d20)', 'd20', [
  {
    range: [1, 2],
    value: 'Constant',
    description: 'Streets full of criminals; visible purses almost certainly lost.',
    modifiers: { urban_encounter: 4 },
  },
  {
    range: [3, 6],
    value: 'Habitual',
    description: 'Population regularly hears of daily crimes; everyone knows a victim.',
    modifiers: { urban_encounter: 3 },
  },
  {
    range: [7, 14],
    value: 'Average',
    description: 'Occasional robberies and violence; stay alert.',
    modifiers: { urban_encounter: 2 },
  },
  {
    range: [15, 18],
    value: 'Infrequent',
    description: 'Some victims exist, but crimes stand out when they occur.',
    modifiers: { urban_encounter: 1 },
  },
  {
    range: [19, 20],
    value: 'Scarce',
    description: 'Most inhabitants have never been crime victims.',
    modifiers: { urban_encounter: 0 },
  },
]);

/**
 * Step 3: Places of Interest - Shops
 */

export const TRADING_POST_SHOPS = new EnclaveLookupTable('Shops (d100)', 'd100', [
  {
    range: [1, 4],
    value: 'Baker (Basic)',
    description: 'Bakes and sells fresh bread and possibly pastries.',
  },
  {
    range: [5, 8],
    value: 'Butcher (Basic)',
    description: 'Processes and sells fresh meat and charcuterie.',
  },
  {
    range: [9, 12],
    value: 'Cooper (Basic)',
    description: 'Makes wooden containers with metal bands (barrels, buckets, etc).',
  },
  {
    range: [13, 16],
    value: 'Carpenter (Basic)',
    description: 'Crafts, carves, and repairs wooden items.',
  },
  {
    range: [17, 24],
    value: 'General Store/Bazaar (Basic)',
    description: 'Sells basic supplies, food, and miscellaneous items.',
  },
  {
    range: [25, 28],
    value: 'Herbalist (Basic)',
    description: 'Sells herbs and non-magical natural remedies.',
  },
  {
    range: [29, 36],
    value: 'Blacksmith (Basic)',
    description: 'Makes and sells metal equipment, tools, armor, and basic weapons.',
  },
  {
    range: [37, 40],
    value: 'Tailor (Basic)',
    description: 'Makes and sells clothes, hats, cloaks, blankets; alters garments.',
  },
  {
    range: [41, 44],
    value: 'Tanner/Taxidermist (Basic)',
    description: 'Works animal hides for practical or aesthetic purposes.',
  },
  {
    range: [45, 48],
    value: 'Roofer (Basic)',
    description: 'Builds roofs using straw, reeds, and other materials.',
  },
  {
    range: [49, 52],
    value: 'Cartwright (Basic)',
    description: 'Makes carts and wagons.',
  },
  {
    range: [53, 56],
    value: 'Weaver (Basic)',
    description: 'Weaves cloth and baskets.',
  },
  {
    range: [57, 59],
    value: 'Alchemist (Specialist)',
    description: 'Prepares and sells potions, herbs, and alchemical ingredients.',
  },
  {
    range: [60, 62],
    value: 'Artist (Specialist)',
    description: 'Painters, sculptors, and other visual artists.',
  },
  {
    range: [63, 65],
    value: 'Bank/Currency Exchange (Specialist)',
    description: 'Conducts banking, gem sales, and currency exchange.',
  },
  {
    range: [66, 68],
    value: 'Shoe Maker (Specialist)',
    description: 'Makes and repairs shoes.',
  },
  {
    range: [69, 71],
    value: 'Foundry (Specialist)',
    description: 'Processes ore and makes metal.',
  },
  {
    range: [72, 74],
    value: 'Mill (Specialist)',
    description: 'Facilities to grind grain.',
  },
  {
    range: [75, 77],
    value: 'Textile Factory (Specialist)',
    description: 'Large-scale weaving with wide variety of materials.',
  },
  {
    range: [78, 80],
    value: 'Jeweler (Specialist)',
    description: 'Makes and sells jewelry and gems.',
  },
  {
    range: [81, 83],
    value: 'Perfumer (Specialist)',
    description: 'Makes and sells perfumes and scented oils.',
  },
  {
    range: [84, 86],
    value: 'Rope Maker (Specialist)',
    description: 'Makes rope and cordage.',
  },
  {
    range: [87, 89],
    value: 'Weapon Smith (Specialist)',
    description: 'Makes and sells quality weapons.',
  },
  {
    range: [90, 92],
    value: 'Armor Smith (Specialist)',
    description: 'Makes and sells armor.',
  },
  {
    range: [93, 95],
    value: 'Magic Shop (Exotic)',
    description: 'Sells magical items, potions, and enhanced equipment. Roll 1d6 for specialty.',
  },
  {
    range: [96, 97],
    value: 'Rare Books (Exotic)',
    description: 'Sells rare and unusual books and manuscripts.',
  },
  {
    range: [98, 99],
    value: 'Curiosity Shop (Exotic)',
    description: 'Sells unusual, rare, and exotic items.',
  },
  {
    range: [100, 100],
    value: 'Black Market (Exotic)',
    description: 'Hidden shop selling illegal, stolen, or dangerous items.',
  },
]);

export const TRADING_POST_SERVICES = new EnclaveLookupTable('Services (d20+)', 'd20', [
  {
    range: [1, 2],
    value: 'Stables',
    description: 'Horse rental and care services.',
  },
  {
    range: [3, 4],
    value: 'Guides',
    description: 'Local guides for travel through dangerous areas.',
  },
  {
    range: [5, 6],
    value: 'Healers',
    description: 'Healing services and medical care.',
  },
  {
    range: [7, 8],
    value: 'Bathhouse',
    description: 'Hot water baths and cleaning services.',
  },
  {
    range: [9, 10],
    value: 'Money Lender',
    description: 'Loans and financial services.',
  },
  {
    range: [11, 12],
    value: 'Tavern',
    description: 'Drinks, food, and social gathering place.',
  },
  {
    range: [13, 14],
    value: 'Temple/Shrine',
    description: 'Religious services and spiritual guidance.',
  },
  {
    range: [15, 16],
    value: 'Entertainer',
    description: 'Performances, music, storytelling.',
  },
  {
    range: [17, 18],
    value: 'Repair Services',
    description: 'General item repair and maintenance.',
  },
  {
    range: [19, 20],
    value: 'Storage/Warehousing',
    description: 'Secure storage for goods and valuables.',
  },
]);

/**
 * All Trading Post Tables exported as a collection
 */
export const TRADING_POST_TABLES = {
  origin: TRADING_POST_ORIGIN,
  age: TRADING_POST_AGE,
  specialty: TRADING_POST_SPECIALTY,
  visitorFlow: TRADING_POST_VISITOR_FLOW,
  condition: TRADING_POST_CONDITION,
  size: TRADING_POST_SIZE,
  populationDensity: TRADING_POST_POPULATION_DENSITY,
  leadership: TRADING_POST_LEADERSHIP,
  lawEnforcement: TRADING_POST_LAW_ENFORCEMENT,
  wealth: TRADING_POST_WEALTH,
  crimeRate: TRADING_POST_CRIME_RATE,
  shops: TRADING_POST_SHOPS,
  services: TRADING_POST_SERVICES,
};
