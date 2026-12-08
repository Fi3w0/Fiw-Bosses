<!-- role: Ranged | summary: Fires a fast blade of energy in a straight line that you must sidestep. -->
The boss winds up for about 1 s while still turning to its target, then sends a tall blade of energy flying in a straight line. Anything the blade touches is damaged and shoved sideways. Use it as a long-range attack that rewards sidestepping.

**How players beat it:** Step sideways when the wind-up ends. The line is locked at the end of the 1 s charge and the blade does not curve.

| | |
|---|---|
| Hits | Any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). Passes through blocks. |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still |
| Starts when | Target within `range` + 5 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `damage` | `14.0` | Damage to each entity hit, once per slash. Scaled by the phase and variant ability multipliers. |
| `speed` | `1.8` | How far the blade moves each step, in blocks. About 18 blocks a second at the default. Keep above `0`: with `0` or less the blade never arrives and the boss stays locked. |
| `range` | `20.0` | How far the blade travels before it vanishes. |
| `width` | `1.4` | Half-width of the blade across the line. Keep above `0`: at exactly `0` the particle code gets stuck in a loop. |
| `chargeTime` | `10` | Wind-up before the blade is released: `10`, about 1 s. `0` or less fires at once. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "slash_wave", "cooldownTicks": 160, "params": { "damage": 14.0, "speed": 2.0, "range": 22.0, "width": 1.5, "chargeTime": 10, "taunt": "&7&lNo escaping this." } }
```

## Details

- The blade moves horizontally in the direction the boss faced when the wind-up ended. It starts 0.5 blocks in front of the boss.
- The hit area is a box of `width + 0.3` blocks each way (along the map axes, not turned with the blade) and about 2.5 blocks high from the boss's feet level.
- Hits are checked once per step, at the blade's position. If `speed` is much larger than about `2 x (width + 0.3)`, the blade can jump over a target.
- Knockback is fixed: 0.9 to the side the victim is on, with a small push forward, plus an upward 0.5.
- There is no line of sight check at the start. The boss uses it on any target within `range` + 5.
- The cast ends when the blade has travelled `range`: with the defaults about 1 s of charge plus 1.2 s of flight.
- `cooldownTicks` (default `60` when left out) starts when the blade is gone. `160` is about 16 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [beam](beam), [sonic_boom](sonic_boom), [melee_slash](melee_slash)
