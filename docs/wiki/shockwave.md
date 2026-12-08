<!-- role: Area | summary: Slams the ground and sends several rings outward that you must jump over. -->
The boss stands still while smoke builds, then slams the ground and sends a number of rings spreading out from that spot. Each ring damages and shoves anyone it passes through, unless they are in the air.

**How players beat it:** Jump as each ring reaches you. A ring misses you while you are rising and when you are more than 3 blocks above the ground at the slam point. Falling or standing on the floor does not save you, and you can be hit again by each new ring.

| | |
|---|---|
| Hits | Any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still |
| Starts when | The boss has a living target (no range limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `damage` | `8.0` | Damage per ring hit. Scaled by the phase and variant ability multipliers. |
| `waves` | `3` | Number of rings. At least `1`. |
| `maxRadius` | `14.0` | How far the rings travel before they vanish, in blocks. |
| `waveSpeed` | `0.55` | How far a ring moves each step (blocks). At least `0.05`. About 5.5 blocks a second at the default. |
| `knockback` | `0.5` | Sideways push away from the slam spot. `0` removes the sideways push (the small upward pop stays). |
| `windupTicks` | `20` | Charge time before the slam: `20`, about 2 s. At least `1`. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "shockwave", "cooldownTicks": 160, "params": { "damage": 10.0, "waves": 3, "maxRadius": 14.0, "waveSpeed": 0.55, "knockback": 0.5, "windupTicks": 20, "taunt": "&6Jump!" } }
```

## Details

- All rings start from the spot where the boss stood when the cast began, even if it is knocked away afterwards.
- Rings leave one after another. The gap between them is `maxRadius / waveSpeed / waves` steps, never less than 4 (about 0.4 s). With the defaults that is 8 steps, about 0.8 s.
- A ring hits anything whose distance from the slam spot is between 1 block inside and 0.4 blocks outside the ring's edge. Each entity is hit at most once per ring, so three rings can hit three times.
- It scans from 0.5 blocks below to 3 blocks above the slam spot. Anything higher is missed.
- Each hit also pops the victim up a little (fixed 0.35).
- The whole cast with the defaults lasts about 6 s (2 s windup plus the time for the last ring to reach 14 blocks).
- `cooldownTicks` (default `60` when left out) starts when the last ring has gone. `160` is about 16 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [slam](slam), [aoe_smash](aoe_smash), [earthquake](earthquake)
