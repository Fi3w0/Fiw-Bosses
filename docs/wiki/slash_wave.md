<!-- role: Ranged | summary: Fires a fast blade of energy in a straight line that you must sidestep. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss winds up for about 1 s while still turning to its target, then **sends a tall blade of energy flying in a straight line**. Anything the blade touches is damaged and shoved sideways. Use it as a long-range attack that rewards sidestepping.

<!-- diagram: line length=20 width=2.8 label="blade" -->
![Hit area](images/slash_wave-area.svg)

> [!TIP]
> **How players beat it:** step sideways when the wind-up ends. The line is locked at the end of the 1 s charge and the blade does not curve.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `damage` | `14.0` | 8 to 22 | Damage to each entity hit, once per slash. Scaled by the phase and variant ability multipliers. |
| `speed` | `1.8` | 1.0 to 2.5 | How far the blade moves each step, in blocks. About 18 blocks a second at the default. At least `0.05` (lower values are raised to it). Above about `2 x (width + 0.3)` it can skip over a target. |
| `range` | `20.0` | 12 to 30 | How far the blade travels before it vanishes. The boss starts it on targets within this plus 5 blocks. |
| `width` | `1.4` | 1.0 to 2.5 | Half-width of the blade across the line. At least `0.1` (lower values are raised to it). A wider blade is harder to sidestep. |
| `chargeTime` | `10` | 6 to 20 | Wind-up before the blade is released: `10`, about 1 s. `0` or less fires at once. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{"type": "slash_wave", "cooldownTicks": 160, "params": {"taunt": "&7&lNo escaping this."}}
```

**Early phase:** slow, thin and weak.

```json
{
  "type": "slash_wave",
  "cooldownTicks": 220,
  "params": {
    "damage": 9.0,
    "speed": 1.2,
    "width": 1.0,
    "chargeTime": 14
  }
}
```

**Last phase:** fast, long and wide.

```json
{
  "type": "slash_wave",
  "cooldownTicks": 110,
  "params": {
    "damage": 18.0,
    "speed": 2.2,
    "range": 26.0,
    "width": 2.0,
    "chargeTime": 8
  }
}
```

## Timeline

<!-- timeline: Charge 1 | Flight 1.2 | cooldown=16 -->
![Timeline](images/slash_wave-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 160`, counted when the blade is gone.

## Details

- Hits any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). It passes through blocks. Damage is normal mob attack, armor applies. The boss stands still.
- Starts when the target is within `range` + 5 blocks. There is no line of sight check at the start. The boss uses it on any target within `range` + 5.
- The blade moves horizontally in the direction the boss faced when the wind-up ended. It starts 0.5 blocks in front of the boss.
- The hit area is a box of `width + 0.3` blocks each way (along the map axes, not turned with the blade) and about 2.5 blocks high from the boss's feet level.
- Hits are checked once per step, at the blade's position. If `speed` is much larger than about `2 x (width + 0.3)`, the blade can jump over a target.
- Knockback is fixed: 0.9 to the side the victim is on, with a small push forward, plus an upward 0.5.
- The cast ends when the blade has travelled `range`: with the defaults about 1 s of charge plus 1.2 s of flight.
- `cooldownTicks` (default `60` when left out) starts when the blade is gone. `160` is about 16 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [beam](beam) · [sonic_boom](sonic_boom) · [melee_slash](melee_slash)
