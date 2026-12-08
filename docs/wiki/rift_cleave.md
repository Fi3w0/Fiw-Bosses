<!-- role: Area | summary: Marks a straight line on the ground, then tears it open for damage and knockback. -->
The boss freezes and draws a warning line of soul and sculk particles on the ground toward its target. After a short wait the line tears open. Anything standing on it takes magic damage and is shoved away from the boss.

**How players beat it:** Step off the line before the windup ends, or jump. The line is a flat strip at floor level, so something airborne high enough is outside it.

| | |
|---|---|
| Hits | Any mob the boss may hit, including creative players (they take no damage). Friendly-fire settings apply. |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still and turns to face the target |
| Starts when | Target within `range` + 6 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `damage` | `16.0` | Magic damage on the hit. Ability multipliers apply. `0` or less = knockback only. |
| `range` | `18.0` | Length of the line in blocks. The cast also starts only if the target is within this plus 6 blocks. |
| `width` | `1.4` | Half-width of the line, in blocks. See Details for how it is measured. |
| `knockback` | `1.2` | Horizontal push away from the boss. A small upward push (0.35) is always added. |
| `windupTicks` | `28` | Warning time before the rift opens, about 2.8 s. `0` opens it on the first step. |
| `lingerTicks` | `12` | How long the rift stays visible after it opens, about 1.2 s. It is visual only and does no extra damage. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "rift_cleave", "cooldownTicks": 160, "params": { "damage": 18, "range": 20, "width": 1.5, "windupTicks": 30, "taunt": "&5The ground splits beneath you." } }
```

## Details

- **Direction:** the line starts at the boss's feet and points at the target's position when the cast starts. It is horizontal and does not turn during the windup, even though the boss keeps looking at the target.
- **Timing at the defaults:** windup about 2.8 s, the hit lands right after it, the cast ends about 1.2 s later (about 4 s in total). The cooldown starts then.
- **Hit shape:** an entity is hit if the middle of its body is within `width` blocks (measured in 3D) of the line, which sits 0.1 blocks above the floor, and it is between the boss and the end of the line. Because the vertical gap counts, an entity jumping high enough, or flying, is outside it. Only entities from 1 block below to 3 blocks above the line are checked.
- **Once per cast:** each entity is hit at most once.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases), [Factions](Factions)
