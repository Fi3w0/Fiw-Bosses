<!-- role: Area | summary: Slams the ground and sends several rings outward that you must jump over. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss stands still while smoke builds, then **slams the ground and sends a number of rings** spreading out from that spot. Each ring damages and shoves anyone it passes through, unless they are in the air.

<!-- diagram: ring radius=14 waves=3 label="shockwave" -->
![Hit area](images/shockwave-area.svg)

> [!TIP]
> **How players beat it:** jump as each ring reaches you. A ring misses you while you are rising and when you are more than 3 blocks above the ground at the slam point. Falling or standing on the floor does not save you, and you can be hit again by each new ring.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `damage` | `8.0` | 4 to 14 | Damage per ring hit. Scaled by the phase and variant ability multipliers. Several rings can hit the same player. |
| `waves` | `3` | 2 to 5 | Number of rings. At least `1` (lower values are raised to 1). More rings means more jumps. |
| `maxRadius` | `14.0` | 8 to 20 | How far the rings travel before they vanish, in blocks. |
| `waveSpeed` | `0.55` | 0.35 to 0.9 | How far a ring moves each step (blocks). At least `0.05`. About 5.5 blocks a second at the default. Faster rings are harder to time. |
| `knockback` | `0.5` | 0.3 to 1.0 | Sideways push away from the slam spot. `0` removes the sideways push (the small upward pop stays). |
| `windupTicks` | `20` | 12 to 40 | Charge time before the slam: `20`, about 2 s. At least `1` (lower values are raised to 1). |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{"type": "shockwave", "cooldownTicks": 160, "params": {"taunt": "&6Jump!"}}
```

**Early phase:** two slow rings with a long windup.

```json
{
  "type": "shockwave",
  "cooldownTicks": 220,
  "params": {
    "damage": 5.0,
    "waves": 2,
    "waveSpeed": 0.4,
    "windupTicks": 30
  }
}
```

**Last phase:** many fast rings, farther out.

```json
{
  "type": "shockwave",
  "cooldownTicks": 120,
  "params": {
    "damage": 11.0,
    "waves": 5,
    "maxRadius": 18.0,
    "waveSpeed": 0.75,
    "windupTicks": 16
  }
}
```

## Timeline

<!-- timeline: Windup 2 | Rings 4 | cooldown=16 -->
![Timeline](images/shockwave-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 160`, counted when the last ring has gone.

## Details

- Hits any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). The boss stands still. Starts when the boss has a living target (no range limit).
- All rings start from the spot where the boss stood when the cast began, even if it is knocked away afterwards.
- Rings leave one after another. The gap between them is `maxRadius / waveSpeed / waves` steps, never less than 4 (about 0.4 s). With the defaults that is 8 steps, about 0.8 s.
- A ring hits anything whose distance from the slam spot is between 1 block inside and 0.4 blocks outside the ring's edge. Each entity is hit at most once per ring, so three rings can hit three times.
- It scans from 0.5 blocks below to 3 blocks above the slam spot. Anything higher is missed.
- Each hit also pops the victim up a little (fixed 0.35).
- The whole cast with the defaults lasts about 6 s (2 s windup plus the time for the last ring to reach 14 blocks).
- `cooldownTicks` (default `60` when left out) starts when the last ring has gone. `160` is about 16 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [slam](slam) · [aoe_smash](aoe_smash) · [earthquake](earthquake)
