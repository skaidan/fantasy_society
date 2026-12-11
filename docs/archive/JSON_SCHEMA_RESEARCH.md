# JSON Schema Research - Medieval Fantasy City Generator

**Status**: Phase 1 - Research & Analysis  
**Last Updated**: 2026-12-06  
**Goal**: Document the structure of exported JSON from watabou's city generator

---

## Repository Information

**Project**: TownGeneratorOS  
**Author**: watabou  
**Repository**: https://github.com/watabou/TownGeneratorOS  
**Language**: Haxe + OpenFL  
**Live Version**: https://watabou.itch.io/medieval-fantasy-city-generator  

---

## Expected JSON Structure (Hypothesis)

Based on the city generator's features and common patterns, the JSON export likely includes:

### 1. City Metadata
```typescript
interface CityMetadata {
  seed: number;              // For reproducible generation
  size: number;              // Grid size (e.g., 15 = 15x15)
  width?: number;            // Actual width in units
  height?: number;           // Actual height in units
  generated_at?: string;     // Timestamp
  version?: string;          // Format version
}
```

### 2. Buildings
```typescript
interface Building {
  id: number;                // Unique identifier
  x: number;                 // X coordinate
  y: number;                 // Y coordinate
  width: number;             // Building width
  height: number;            // Building height
  type?: string;             // Category (house, shop, etc.)
  condition?: string;        // Quality/condition
  tags?: string[];           // Additional classifications
}
```

### 3. Streets/Roads
```typescript
interface Street {
  id?: number;
  x: number;
  y: number;
  width?: number;            // Street width
  height?: number;           // Street height
  type?: string;             // Road type
}
```

### 4. Districts/Zones
```typescript
interface District {
  id?: number;
  x: number;
  y: number;
  width: number;
  height: number;
  type?: string;             // District type
  name?: string;             // Optional district name
}
```

### 5. Points of Interest / Landmarks
```typescript
interface Landmark {
  id?: number;
  x: number;
  y: number;
  type: string;              // e.g., "castle", "temple", etc.
  name?: string;
  size?: "small" | "medium" | "large";
}
```

### 6. Top-Level Structure
```typescript
interface CityExport {
  seed: number;
  size: number;
  metadata?: CityMetadata;
  buildings: Building[];
  streets?: Street[];
  districts?: District[];
  landmarks?: Landmark[];
  water?: WaterFeature[];     // If water is included
}
```

---

## Known Features (from UI/UX)

Based on the online generator UI, we know it supports:

✅ **Variable city size** - User selectable (small to large)  
✅ **Seed-based generation** - Reproducible with same seed  
✅ **Style/Theme options** - Different architectural styles available  
✅ **Buildings** - Various types with different shapes  
✅ **Streets** - Connected road network  
✅ **Districts** - Visible zones/regions  
✅ **Landmarks** - Notable structures (castle, temple, etc.)  
✅ **Water bodies** - Water features (mentioned in UI)  

---

## Export Mechanism

**How to Export**:
1. Open generator: https://watabou.itch.io/medieval-fantasy-city-generator
2. Right-click on generated city
3. Look for context menu option (likely "Export", "Save", or "Download")
4. Select JSON format
5. Browser downloads `city.json` or similar

**Expected File Size**:
- Small city (10x10): ~10-50 KB
- Medium city (20x20): ~50-200 KB
- Large city (40x40): ~200KB-1MB

---

## Research Tasks (TODO)

### High Priority
- [ ] **Download actual JSON samples** to verify structure
  - [ ] Small city export
  - [ ] Large city export
  - [ ] City with different style
  
- [ ] **Analyze actual JSON files**
  - [ ] Parse structure manually
  - [ ] Identify all top-level keys
  - [ ] Map all object properties
  - [ ] Determine data types for each field

- [ ] **Create TypeScript interfaces** based on actual data
  - [ ] Update city.types.ts
  - [ ] Add comments for each field
  - [ ] Include validation hints

### Medium Priority
- [ ] Check for any format versioning
- [ ] Verify coordinate system (pixel-based? grid-based?)
- [ ] Look for performance/optimization data
- [ ] Identify optional vs required fields

### Nice-to-Have
- [ ] Compare multiple city sizes to understand scaling
- [ ] Test with City Viewer for 3D visualization
- [ ] Document any undocumented fields found
- [ ] Create examples with annotations

---

## Related Tools

- **City Generator**: https://watabou.itch.io/medieval-fantasy-city-generator
- **City Viewer** (3D): https://watabou.itch.io/city-viewer
- **TownGenerator Styles**: https://watabou.github.io/city_styles.html

---

## Notes

- The generator is open source (Haxe), but we don't need to understand Haxe implementation
- Focus on **JSON structure only**
- Previous work on other watabou generators suggests well-structured, predictable JSON
- Format likely stable (project is established)

---

## Next Steps

1. ✅ Create this research document
2. ⏭️ **[URGENT]** Generate and download sample JSON files
3. ⏭️ Parse samples and verify structure
4. ⏭️ Update TypeScript interfaces with actual structure
5. ⏭️ Create comprehensive JSON_SCHEMA.md
