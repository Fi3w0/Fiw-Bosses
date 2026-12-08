<!-- role: Ranged | summary: Gathers sparks for 2 s, then fires a fixed laser that burns anyone standing in it. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss freezes while sparks gather for about 2 s, then **fires a particle laser** at the spot where the target stood. The laser stays on for several seconds and hurts any player inside it, over and over. It never turns, so it punishes standing still.

<!-- diagram: line length=40 width=1.8 label="beam" -->
![Hit area](images/beam-area.svg)

> [!TIP]
> **How players beat it:** move out of the line before the laser appears. The aim is locked at the end of the 2 s gathering, and it does not follow you afterwards. You can also stand behind the point it was aimed at, since the beam ends there.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `damage` | `3.0` | 2 to 6 | Damage per hit while inside the beam. Players can be hit about twice a second, so it adds up. Scaled by the phase and variant ability multipliers. |
| `width` | `0.9` | 0.6 to 1.8 | Half-width of the beam in blocks. A player is hit when the middle of their body is within this distance of the beam's centre line. |
| `duration` | `50` | 30 to 100 | How long the beam stays on: `50`, about 5 s. Does not include the 2 s gathering. At least `1` (lower values are raised to 1). |
| `particle` | `"minecraft:electric_spark"` |  | Particle for the outer beam. An invalid or non-simple particle id falls back to the default. |
| `coreParticle` | `"minecraft:end_rod"` |  | Particle for the core of the beam. Same fallback. |
| `maxLength` | `40.0` | 20 to 50 | Longest the beam can be, in blocks. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{"type": "beam", "cooldownTicks": 150, "params": {"taunt": "&3&lFocus beam, incoming!"}}
```

**Early phase:** thin and short.

```json
{
  "type": "beam",
  "cooldownTicks": 200,
  "params": {
    "damage": 2.0,
    "width": 0.7,
    "duration": 30
  }
}
```

**Last phase:** wide, long and strong.

```json
{
  "type": "beam",
  "cooldownTicks": 110,
  "params": {
    "damage": 5.0,
    "width": 1.5,
    "duration": 80,
    "maxLength": 45.0
  }
}
```

## Timeline

<!-- timeline: Gather 2 | Beam 5 | cooldown=15 -->
![Timeline](images/beam-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 150`, counted when the beam ends.

## Details

- Hits players only, along the beam. No faction check. Damage is magic and ignores armor. Other mobs are not hurt.
- Starts when the target is between 3 and 35 blocks away. The boss stands still and faces the target.
- The gathering lasts a fixed 20 steps (about 2 s). The aim point is the middle of the target's body at the end of it. The cast with the defaults lasts about 7 s.
- The beam starts at the boss's eye level and ends at the locked aim point (or `maxLength`, if that is shorter). It does not reach past the point where the target stood, and it does not stop at walls.
- It tries to hurt every step, but a player's normal hit cooldown limits it to roughly one hit every half second.
- `cooldownTicks` (default `60` when left out) starts when the beam ends. `150` is about 15 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [slash_wave](slash_wave) · [sonic_boom](sonic_boom) · [chain_lightning](chain_lightning)
