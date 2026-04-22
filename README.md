# The Dark Labyrinth

A gritty dark-fantasy 2D roguelite. You are a warrior who enters the Labyrinth. The Labyrinth is so vast that people *live* in it — there are shops and rest-houses tucked between corridors crawling with monsters. At the center sleeps the Minotaur. Most who go in don't come back. The ones who do, come back changed — and next time, they bring friends.

## Pitch

- **Genre:** Top-down 2D roguelite dungeon crawler (Diablo-ish loop, *not* isometric)
- **Core run:** Descend procedurally generated labyrinth floors; reach the center; fight the Minotaur
- **Party:** Up to 4 (you + 3 companions recruited mid-run)
- **Meta-progression:** Each run unlocks one companion as a future starting option. Runs get harder each iteration.
- **Art direction:**
  - *In-world:* gritty, stylized 80s-arcade vibe (think Gauntlet / Golden Axe with a darker palette)
  - *NPC interaction:* stylized but more realistic full-art portraits during dialogue

See [`DESIGN.md`](./DESIGN.md) for the full design doc.

## Current state

**Commit 1 — the scaffolding.** What works right now:

- Game window opens, shows a procedurally generated maze
- You control a warrior with `WASD` / arrow keys; camera follows
- State manager wired for Title → Dungeon → Combat → Dialogue transitions
- Clean module layout with TODO stubs for every system described in the design doc

What doesn't work yet (the fun part, to be built):
- Combat
- NPC dialogue + portraits
- Companion recruitment / party
- Shops and rest-houses
- Minotaur / boss fight
- Meta-progression & save data
- Art assets (everything is placeholder rectangles)

## Setup

Requires **Python 3.11+**.

```bash
git clone https://github.com/<you>/the-dark-labyrinth.git
cd the-dark-labyrinth

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -e .
python main.py
```

Or with [uv](https://github.com/astral-sh/uv):

```bash
uv sync
uv run python main.py
```

## Controls

| Key | Action |
| --- | --- |
| `WASD` / Arrows | Move |
| `Esc` | Quit |
| `F3` | Toggle debug overlay (FPS, coords) |

## Project layout

```
the-dark-labyrinth/
├── main.py                    # Entry point
├── pyproject.toml
├── DESIGN.md                  # Game design doc — read this second
├── src/labyrinth/
│   ├── game.py                # Main Game class + loop
│   ├── config.py              # Constants (screen size, tile size, palette)
│   ├── states/                # Scene/state machine (title, dungeon, combat, dialogue)
│   ├── world/                 # Maze generation, tiles, dungeon levels
│   ├── entities/              # Player, companions, enemies, stats
│   ├── combat/                # Combat engine (stub)
│   ├── dialogue/              # NPC dialogue system + portrait renderer (stub)
│   ├── ui/                    # HUD, menus
│   └── progression/           # Save file, unlocks, run scaling
├── assets/                    # Sprites, portraits, sounds (placeholder)
├── data/                      # JSON configs for enemies, companions, dialogue
└── tests/
```

## Roadmap (next steps)

See `TODO` markers in code. Highest-leverage pieces next:

1. **Combat engine** — decide real-time vs. turn-based first. `src/labyrinth/combat/engine.py`
2. **Room-based dungeon generator** — current recursive-backtracker maze is fine for corridors, but we want rooms big enough for shops, NPCs, and combat arenas. `src/labyrinth/world/generator.py`
3. **Dialogue system + portrait renderer** — driven by JSON in `data/dialogue/`
4. **Companion recruitment & party rendering**

## License

MIT — see [`LICENSE`](./LICENSE).
