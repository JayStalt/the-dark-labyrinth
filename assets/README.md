# Assets

Placeholder directory. Drop art and sound here as it's made.

## Structure

```
assets/
├── sprites/      # In-world pixel art (player, enemies, tiles, VFX)
├── portraits/    # NPC portraits shown during dialogue (painted style)
├── fonts/        # Custom bitmap fonts (swap out the default monospace)
└── sounds/       # SFX + music
```

## Naming

Use snake_case and match the `id` field from the matching JSON when relevant:

- `sprites/player_warrior.png`
- `sprites/enemies/giant_rat.png`
- `portraits/the_lamplighter.png`
- `sounds/sfx/attack_light.wav`

## Style targets

See [`DESIGN.md`](../DESIGN.md) §6.

- **In-world:** 16×16 or 24×24 pixel art. Palette per biome (~16 colors). Dark and cold outer → warm and wrong deep. Reference mood: Gauntlet, Golden Axe, Hyper Light Drifter at its darkest.
- **Portraits:** painted / digital-painting-over-sketch. Half-body, sized ~40% screen. Background stays dungeon but dimmed. Reference mood: Disco Elysium, Darkest Dungeon narrator art, Pentiment.

## License note

Only commit assets you own or that are licensed for redistribution under terms compatible with this repo's MIT license. Keep a `CREDITS.md` updated with any third-party attribution.
