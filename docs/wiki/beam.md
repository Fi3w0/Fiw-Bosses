<!-- role: Ranged | summary: Gathers sparks for 2 s, then fires a fixed laser that burns anyone standing in it. -->
The boss freezes while sparks gather for about 2 s, then fires a particle laser at the spot where the target stood. The laser stays on for several seconds and hurts any player inside it, over and over. It never turns, so it punishes standing still.

**How players beat it:** Move out of the line before the laser appears. The aim is locked at the end of the 2 s gathering, and it does not follow you afterwards. You can also stand behind the point it was aimed at, since the beam ends there.

| | |
|---|---|
| Hits | Players only, along the beam. No faction check. |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still and faces the target |
| Starts when | Target between 3 and 35 blocks away |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `damage` | `3.0` | Damage per hit while inside the beam. Scaled by the phase and variant ability multipliers. |
| `width` | `0.9` | Half-width of the beam in blocks. A player is hit when the middle of their body is within this distance of the beam's centre line. |
| `duration` | `50` | How long the beam stays on: `50`, about 5 s. Does not include the 2 s gathering. `0` or less skips the beam. |
| `particle` | `"minecraft:electric_spark"` | Particle for the outer beam. An invalid or non-simple particle id falls back to the default. |
| `coreParticle` | `"minecraft:end_rod"` | Particle for the core of the beam. Same fallback. |
| `maxLength` | `40.0` | Longest the beam can be, in blocks. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "beam", "cooldownTicks": 150, "params": { "damage": 4.0, "width": 1.2, "duration": 50, "particle": "minecraft:electric_spark", "coreParticle": "minecraft:end_rod", "maxLength": 40.0, "taunt": "&3&lFocus beam, incoming!" } }
```

## Details

- The gathering lasts a fixed 20 steps (about 2 s). The aim point is the middle of the target's body at the end of it. The cast with the defaults lasts about 7 s.
- The beam starts at the boss's eye level and ends at the locked aim point (or `maxLength`, if that is shorter). It does not reach past the point where the target stood, and it does not stop at walls.
- It tries to hurt every step, but a player's normal hit cooldown limits it to roughly one hit every half second.
- Other mobs are not hurt.
- `cooldownTicks` (default `60` when left out) starts when the beam ends. `150` is about 15 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [slash_wave](slash_wave), [sonic_boom](sonic_boom), [chain_lightning](chain_lightning)
