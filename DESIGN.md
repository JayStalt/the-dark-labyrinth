# The Dark Labyrinth — Design Doc

*This document is the north star. When in doubt about a feature's direction, consult (or update) this file.*

## 1. High-concept

You are a warrior. You descend into the Labyrinth of Minos. You will probably die. When you do, you start a new run — harder — but with one new companion option unlocked from whoever you recruited last time. The Labyrinth is endless corridors, scattered settlements of outcasts, hidden shrines, and the Minotaur at the center.

## 2. Pillars

1. **Dread, not spectacle.** Tone is gritty dark fantasy. The player should feel small in a place bigger than them.
2. **Runs feel like expeditions, not obstacle courses.** You can rest, shop, and meet people between fights.
3. **Meta-progression is about *who*, not *what*.** You unlock companions, not stat boosts. Power comes from who you bring.
4. **Two visual registers.**
   - *Exploration / combat:* stylized 80s-arcade pixel art. Readable silhouettes. Limited palette per biome.
   - *NPC interaction:* painted, more realistic stylized portraits. The contrast is the feature, not an accident.

## 3. Game loop

### Macro loop (across runs)
1. **Camp** (hub/meta screen) → pick starting companion(s) from unlocked pool
2. Enter run → play
3. Die or win → return to Camp with one new companion unlocked (whoever you recruited that you hadn't before)
4. Run counter increments → enemies/floors scale

### Meso loop (a single run)
1. Enter Floor 1 of the Labyrinth
2. Explore → find settlements, shops, rest spots, recruits, monsters, the stairs down
3. Descend → Floor 2, Floor 3 … each larger and deadlier
4. Reach the center of the final floor → Minotaur fight
5. Win or die → back to Camp

### Micro loop (moment-to-moment)
- Move through corridors with `WASD`
- Encounter monsters → combat
- Encounter NPCs → dialogue (art style shifts to portrait view)
- Find items, gold, lore fragments
- Manage party HP, resources

## 4. Characters

### The Warrior (default / starting)
Melee, high HP, slow. Baseline player — always playable.

### Companions (unlockable, pooled)
Recruited mid-run by meeting them in the Labyrinth and completing a short interaction / quest / payment. After the run, if they survived (or even if they didn't — TBD), they're unlocked as a future starting option.

Each companion has:
- Role (Tank / DPS / Support / Skirmisher / Caster)
- Signature ability
- Personality + voice (short dialogue barks in combat, longer lines in camp)
- A one-line hook ("A former priestess of a god nobody remembers.")

Target: **10–12 companions** at v1. Design 3 for the vertical slice.

### Enemies
Tiered roughly by floor depth:
- **Outer corridors:** rats, stray dogs, desperate bandits
- **Mid depths:** cultists, ghouls, things that weren't human to start
- **Deep:** demons, broken war-constructs, the Minotaur's wardens
- **Center:** the Minotaur

### NPCs (non-combat inhabitants)
The Labyrinth has permanent dwellers — shopkeepers, hermits, lost nobles, wandering prophets. They don't follow you; they're fixed encounters on specific floors. These carry the lore and the painted-portrait art moments.

## 5. Systems

### 5.1 Procedural generation
**v1 (current):** Recursive-backtracker perfect maze. Good for "corridors."

**v2 (needed):** BSP or room-based generator that produces:
- Combat arenas (wider rooms with enemy encounters)
- Shops / rest-stops (small rooms, fixed-ish furniture + NPC)
- Junction hubs
- Dead-end treasure rooms
- A guaranteed path from spawn to stairs down

Each floor has a **theme** that drives palette, enemy pool, and encounter tables.

-time action or turn-based?
Recommendation leaning real-time with hit-stun (Gauntlet/Hades DNA) to match the 80s arcade pillar. Turn-based would be cheaper to build and fits the party-of-4 fantasy but clashes with the tone. **Decide before building combat.**

### 5.2 Combat — **real-time** (decided)

**Paradigm:** Real-time action, like an arcade cabinet. Gauntlet / Golden Axe DNA. You swing, you dodge, you get hit. This matches the 80s-arcade pillar and keeps the tone propulsive.

**Two flavors of combat:**
- *Inline combat* — regular mobs spawn in dungeon rooms/corridors and are fought directly in `DungeonState`. No scene transition. (Most combat is this.)
- *Arena encounters* — scripted set-pieces and the Minotaur boss push `CombatState`, which locks the camera, controls spawn waves, and gates progression until resolved.

**Actions (v1):**
- Light attack (short windup, short reach, chainable)
- Heavy attack (longer windup, knockback, can break guard)
- Dodge-roll (i-frames, short cooldown)
- Ability (class-specific, resource-gated)

**Stats (placeholder):** `hp`, `atk`, `def`, `spd`, `crit`. Damage formula stub: `max(1, atk - target.def)` with ±10% jitter and a crit multiplier. Keep it lean; expand only when a system demands it.

**Party in real-time:** Companions AI-follow the leader and auto-engage nearby enemies. A single button lets the player issue a "hold / aggro swap" command. Avoid full tactical control — it breaks the arcade feel.

### 5.3 Party
- Up to 4 characters (player + 3 companions)
- In exploration: leader follows input, others tail in a "snake" formation
- In combat: all 4 act
- If a companion dies mid-run, they're gone *for that run* but not permanently removed from the roster

### 5.4 Dialogue & portraits
- JSON-driven dialogue trees in `data/dialogue/<npc_id>.json`
- When talking, the view shifts: corridor backgrounds dim, a portrait (full-body or bust, painted style) slides in
- Text box with typed-out text, optional choice branches

### 5.5 Shops & rest
- **Shops** sell gear, potions, ability scrolls. Paid in gold dropped by enemies.
- **Rest spots** let you sit and restore HP at the cost of triggering a "time passes" event (wandering monster? something worse?)

### 5.6 Meta-progression
- Single save file tracking: runs completed, companions unlocked, current difficulty tier
- No permanent stat upgrades — the *content* unlocks, but raw power doesn't inflate
- Difficulty scaling: each completed run (win *or* loss) adds +1 to `run_number`, which scales enemy HP/damage by a modest curve (something like `1 + 0.1 * run_number`, tunable)

## 6. Art direction

### In-world (exploration + combat)
- Pixel art, roughly **16×16** or **24×24** per tile
- Palette per biome, max ~16 colors each, dark and cold (outer) → warm and wrong (deep)
- Animations: 2–4 frames per action. No bloat.
- Reference mood: Gauntlet, Golden Axe, Hyper Light Drifter at its darkest, Dark Souls environmental dread

### NPC interaction
- Painted / digital-painting-over-sketch style
- Half-body portraits sized ~40% of screen
- Background stays dungeon but dimmed/blurred
- Reference mood: Disco Elysium, Darkest Dungeon narrator art, Pentiment

## 7. Audio (deferred but noted)
- Low ambient drones in corridors
- Combat: punchy, slightly distorted (FM synth, 80s arcade flavor)
- Dialogue: silence or a quiet under-score, letting text carry weight

## 8. Scope — what's in v1

**Must have:**
- 3 floors with different themes
- 3 unlockable companions
- ~8 enemy types + Minotaur
- Combat, dialogue, shops, rest
- Meta-progression (save file, unlocks, run scaling)

**Nice to have:**
- Biome-specific music
- A handful of optional NPCs with lore-only interactions
- An "elite" enemy variant system

**Out of scope for v1:**
- Multiplayer
- Voice acting
- Procedurally generated quests

## 9. Open questions

- [x] ~~Real-time or turn-based combat?~~ **Real-time.** (Arcade feel.)
- [ ] Grid-based or free movement in exploration? *(current code is free/pixel movement; easy to switch)*
- [ ] Do companions persist mid-run if killed, or gone-for-that-run? *(favoring gone-for-run for tension)*
- [ ] Is the hub "Camp" in the Labyrinth itself, or outside it?
- [ ] Permadeath on total party wipe only, or individual permadeath between runs?
