/**
 * Society Model
 *
 * Object-oriented wrapper around the Society data structure,
 * providing convenient methods for accessing and manipulating
 * society data with type safety.
 */

import { Society, Faction, NPC, Conflict, Economy, SocialHierarchy, Culture } from '../types';

export class SocietyModel {
  private data: Society;

  constructor(data: Society) {
    this.data = data;
  }

  // ==================== ACCESSORS ====================

  getId(): string {
    return this.data.id;
  }

  getName(): string {
    return this.data.name;
  }

  getCityId(): string {
    return this.data.cityId;
  }

  getSeed(): number {
    return this.data.seed;
  }

  getGeneratedAt(): Date {
    return this.data.generatedAt;
  }

  getRawData(): Society {
    return this.data;
  }

  // ==================== FACTIONS ====================

  getFactions(): Faction[] {
    return this.data.factions;
  }

  getFactionCount(): number {
    return this.data.factions.length;
  }

  getFactionById(id: string): Faction | undefined {
    return this.data.factions.find((f) => f.id === id);
  }

  getFactionsByType(type: Faction['type']): Faction[] {
    return this.data.factions.filter((f) => f.type === type);
  }

  getMostInfluentialFaction(): Faction | undefined {
    return this.data.factions.reduce((max, f) => (f.influence > (max?.influence ?? 0) ? f : max));
  }

  getActiveFactions(): Faction[] {
    return this.data.factions.filter((f) => f.isActive);
  }

  // ==================== NPCs ====================

  getNPCs(): NPC[] {
    return this.data.npcs;
  }

  getNPCCount(): number {
    return this.data.npcs.length;
  }

  getNPCById(id: string): NPC | undefined {
    return this.data.npcs.find((n) => n.id === id);
  }

  getNPCsByFaction(factionId: string | 'independent'): NPC[] {
    return this.data.npcs.filter((n) => n.faction === factionId);
  }

  getNPCsByProfession(profession: string): NPC[] {
    return this.data.npcs.filter((n) => n.profession.toLowerCase() === profession.toLowerCase());
  }

  getNPCsByArchetype(archetype: NPC['archetype']): NPC[] {
    return this.data.npcs.filter((n) => n.archetype === archetype);
  }

  getMostInfluentialNPCs(count: number = 5): NPC[] {
    return [...this.data.npcs].sort((a, b) => b.influence - a.influence).slice(0, count);
  }

  getNPCsByTrait(trait: string): NPC[] {
    return this.data.npcs.filter((n) =>
      n.traits.some((t) => t.toLowerCase().includes(trait.toLowerCase()))
    );
  }

  getAliveNPCs(): NPC[] {
    return this.data.npcs.filter((n) => n.isAlive);
  }

  // ==================== ECONOMY ====================

  getEconomy(): Economy {
    return this.data.economy;
  }

  getGDP(): number {
    return this.data.economy.gdp;
  }

  getEconomicStability(): number {
    return this.data.economy.economicStability;
  }

  getWealthDistribution() {
    return this.data.economy.wealth;
  }

  getGiniCoefficient(): number {
    return this.data.economy.wealth.gini;
  }

  getMajorMerchants(): NPC[] {
    return this.data.economy.majorMerchants
      .map((id) => this.getNPCById(id))
      .filter((n): n is NPC => n !== undefined);
  }

  getPrimaryArtisans(): NPC[] {
    return this.data.economy.primaryArtisans
      .map((id) => this.getNPCById(id))
      .filter((n): n is NPC => n !== undefined);
  }

  // ==================== HIERARCHY ====================

  getHierarchy(): SocialHierarchy {
    return this.data.hierarchy;
  }

  getSocialClasses() {
    return this.data.hierarchy.classes;
  }

  getMobilityRate(): number {
    return this.data.hierarchy.mobilityRate;
  }

  getHighestClass() {
    return this.data.hierarchy.classes.sort((a, b) => b.rank - a.rank)[0];
  }

  getLowestClass() {
    return this.data.hierarchy.classes.sort((a, b) => a.rank - b.rank)[0];
  }

  // ==================== CULTURE ====================

  getCulture(): Culture {
    return this.data.culture;
  }

  getCultureName(): string {
    return this.data.culture.name;
  }

  getProgressiveness(): number {
    return this.data.culture.progressiveness;
  }

  getMaterialism(): number {
    return this.data.culture.materialism;
  }

  getCollectivism(): number {
    return this.data.culture.collectivism;
  }

  getMilitarism(): number {
    return this.data.culture.militarism;
  }

  // ==================== CONFLICTS ====================

  getConflicts(): Conflict[] {
    return this.data.conflicts;
  }

  getConflictCount(): number {
    return this.data.conflicts.length;
  }

  getConflictById(id: string): Conflict | undefined {
    return this.data.conflicts.find((c) => c.id === id);
  }

  getActiveConflicts(): Conflict[] {
    return this.data.conflicts.filter((c) => c.status === 'active' || c.status === 'escalating');
  }

  getConflictsByIntensity(minIntensity: number): Conflict[] {
    return this.data.conflicts.filter((c) => c.intensity >= minIntensity);
  }

  getHighestIntensityConflict(): Conflict | undefined {
    return this.data.conflicts.reduce((max, c) => (c.intensity > (max?.intensity ?? 0) ? c : max));
  }

  // ==================== STATISTICS ====================

  getStatistics() {
    return {
      npcCount: this.getNPCCount(),
      factionCount: this.getFactionCount(),
      conflictCount: this.getConflictCount(),
      aliveNPCCount: this.getAliveNPCs().length,
      averageFactionSize:
        this.getFactionCount() > 0 ? this.getNPCs().length / this.getFactionCount() : 0,
      averageNPCInfluence:
        this.getNPCCount() > 0
          ? this.getNPCs().reduce((sum, n) => sum + n.influence, 0) / this.getNPCCount()
          : 0,
      averageFactionInfluence:
        this.getFactionCount() > 0
          ? this.getFactions().reduce((sum, f) => sum + f.influence, 0) / this.getFactionCount()
          : 0,
      economicStability: this.getEconomicStability(),
      gdp: this.getGDP(),
      gini: this.getGiniCoefficient(),
      activeConflictCount: this.getActiveConflicts().length,
    };
  }

  // ==================== RELATIONSHIPS ====================

  getNPCRelationships(npcId: string): Array<{ targetId: string; type: string; affinity: number }> {
    const npc = this.getNPCById(npcId);
    return npc?.relationships ?? [];
  }

  getFactionRelationships(factionId: string) {
    const faction = this.getFactionById(factionId);
    if (!faction) return { rivals: [], allies: [], enemies: [] };
    return {
      rivals: faction.rivals,
      allies: faction.allies,
      enemies: faction.enemies,
    };
  }

  getConflictingFactions(): Array<[Faction, Faction]> {
    const pairs: Array<[Faction, Faction]> = [];
    const conflicts = this.getConflicts();

    conflicts.forEach((conflict) => {
      const factionIds = conflict.parties.map((p) => p.id).filter((id) => this.getFactionById(id));

      for (let i = 0; i < factionIds.length; i++) {
        for (let j = i + 1; j < factionIds.length; j++) {
          const f1 = this.getFactionById(factionIds[i]);
          const f2 = this.getFactionById(factionIds[j]);
          if (f1 && f2) {
            pairs.push([f1, f2]);
          }
        }
      }
    });

    return pairs;
  }

  // ==================== VALIDATION ====================

  isValid(): boolean {
    // Basic validity checks
    if (!this.data.id || !this.data.name) return false;
    if (this.data.factions.length === 0) return false;
    if (this.data.npcs.length === 0) return false;
    if (!this.data.economy || !this.data.hierarchy) return false;

    return true;
  }

  getValidationErrors(): string[] {
    const errors: string[] = [];

    if (!this.data.id) errors.push('Missing society ID');
    if (!this.data.name) errors.push('Missing society name');
    if (this.data.factions.length === 0) errors.push('No factions defined');
    if (this.data.npcs.length === 0) errors.push('No NPCs defined');

    // Check for orphaned faction references
    const factionIds = new Set(this.data.factions.map((f) => f.id));
    this.data.npcs.forEach((npc) => {
      if (npc.faction !== 'independent' && !factionIds.has(npc.faction)) {
        errors.push(`NPC ${npc.id} references non-existent faction ${npc.faction}`);
      }
    });

    // Check for orphaned NPC references in conflicts
    const npcIds = new Set(this.data.npcs.map((n) => n.id));
    this.data.conflicts.forEach((conflict) => {
      conflict.parties.forEach((party) => {
        if (!factionIds.has(party.id) && !npcIds.has(party.id)) {
          errors.push(`Conflict ${conflict.id} references non-existent entity ${party.id}`);
        }
      });
    });

    return errors;
  }
}
