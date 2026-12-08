<!-- role: Area | summary: Marks a straight line on the ground, then tears it open for damage and knockback. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss freezes and **draws a warning line** of soul and sculk particles on the ground toward its target. After a short wait the line tears open, and anything standing on it takes magic damage and is shoved away from the boss. The line never turns once the windup starts, so it rewards players who move.

<!-- diagram: line length=18 width=2.8 label="rift" -->
![Hit area](images/rift_cleave-area.svg)

> [!TIP]
> **How players beat it:** step off the line before the windup ends, or jump. The line is a flat strip at floor level, so something airborne high enough is outside it.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `damage` | `16.0` | 8 to 28 | Magic damage on the hit. Ability multipliers apply. `0` or less makes it knockback only. |
| `range` | `18.0` | 12 to 30 | Length of the line in blocks. The cast also starts only if the target is within this plus 6 blocks. |
| `width` | `1.4` | 1 to 2.5 | Half-width of the line, in blocks, so the strip is twice this wide. Raising it leaves less room to dodge sideways. See Details for how it is measured. |
| `knockback` | `1.2` | 0.6 to 2 | Horizontal push away from the boss. A small upward push (0.35) is always added. |
| `windupTicks` | `28` | 18 to 40 | Warning time before the rift opens, about 2.8 s. This is the players' time to move: `18` is hard, `40` is easy. `0` opens it on the first step. |
| `lingerTicks` | `12` | 6 to 20 | How long the rift stays visible after it opens, about 1.2 s. It is visual only and does no extra damage. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{ "type": "rift_cleave", "cooldownTicks": 160, "params": { "taunt": "&5The ground splits beneath you." } }
```

**Warning shot** for an early phase: long windup, low damage.

```json
{
  "type": "rift_cleave",
  "cooldownTicks": 200,
  "params": { "windupTicks": 38, "damage": 10, "width": 1.0 }
}
```

**Enraged** for the last phase: long, wide, short warning.

```json
{
  "type": "rift_cleave",
  "cooldownTicks": 110,
  "params": { "windupTicks": 20, "damage": 24, "range": 26, "width": 2.2, "knockback": 1.6 }
}
```

## Timeline

<!-- timeline: Windup 2.8 | Linger 1.2 | cooldown=16 -->
![Timeline](images/rift_cleave-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 160`. It starts when the cast ends, about 4 s after it began.

## Details

- **Who is hit:** any mob the boss may hit, including creative players (they take no damage). Friendly-fire settings apply.
- **Starts when:** the target is within `range` + 6 blocks. The boss stands still and turns to face the target.
- **Direction:** the line starts at the boss's feet and points at the target's position when the cast starts. It is horizontal and does not turn during the windup, even though the boss keeps looking at the target.
- **Timing at the defaults:** windup about 2.8 s, the hit lands right after it, the cast ends about 1.2 s later (about 4 s in total).
- **Hit shape:** an entity is hit if the middle of its body is within `width` blocks (measured in 3D) of the line, which sits 0.1 blocks above the floor, and it is between the boss and the end of the line. Because the vertical gap counts, an entity jumping high enough, or flying, is outside it. Only entities from 1 block below to 3 blocks above the line are checked.
- **Once per cast:** each entity is hit at most once.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [earthquake](earthquake)
