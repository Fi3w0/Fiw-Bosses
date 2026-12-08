<!-- role: Melee | summary: A telegraphed blade sweep in front of the boss that hits everything it passes. -->
![role: Melee](https://img.shields.io/badge/role-Melee-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss stops, turns to face its target and shows a smoke arc for under a second. Then **a blade sweeps along that arc** from the boss's left to its right and hurts everything it passes through. Stack several with different `roll` values for a cross-slash combo.

<!-- diagram: cone radius=4.5 angle=180 label="sweep" -->
![Hit area](images/arc_slash-area.svg)

> [!TIP]
> **How players beat it:** watch the smoke preview and leave the arc, or get behind the boss. The arc is locked the moment the sweep begins, so moving out during the sweep works. You can also stand outside `radius` plus `hitRadius`.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `arc` | `180.0` | 90 to 360 | Total sweep angle in degrees. `90` is a narrow cut, `360` is a full circle with no safe side. No clamp. |
| `radius` | `4.5` | 3 to 8 | Distance of the arc from the boss, in blocks. Also sets the start distance (`radius` + 3). No clamp. |
| `damage` | `12.0` | 6 to 20 | Damage per entity hit, reduced by armor. Multiplied by the boss's ability damage scale (phase and variant multipliers). |
| `duration` | `8` | 6 to 14 | Length of the sweep in steps. `8` is about 0.8 s. Faster is harder to react to, slower gives players time to leave. At least `1`, lower values are raised to `1`. |
| `points` | `28` | 20 to 40 | Number of sample points along the arc, `points + 1` in all. More points make a smoother arc and leave fewer gaps for targets to slip through. At least `1`, lower values are raised to `1`. |
| `yOffset` | `1.1` | 0.5 to 1.5 | Height of the arc above the boss's feet, in blocks. |
| `height` | `1.0` | 0 to 2 | How much the arc bulges upward at its middle, in blocks. |
| `roll` | `0.0` | -45 to 45 | Tilts the arc in degrees. Positive raises the right end (the end of the sweep) and lowers the left start. Negative does the opposite. Use it to make a second slash cross the first. |
| `hitRadius` | `1.2` | 0.8 to 2 | Hit box half-width around each sample point. The box is `hitRadius` wide to each side and `hitRadius` + 0.5 tall up and down. Bigger is more forgiving for the boss. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test in your arena.

```json
{ "type": "arc_slash", "cooldownTicks": 80, "params": { "taunt": "&7...one strike." } }
```

**Light cut** for an early phase: narrow and gentle.

```json
{
  "type": "arc_slash",
  "cooldownTicks": 100,
  "params": { "arc": 120, "damage": 8.0, "duration": 12 }
}
```

**Cross slash** for the last phase: wide, fast and tilted. Pair it with a second entry using `"roll": -30`.

```json
{
  "type": "arc_slash",
  "cooldownTicks": 50,
  "params": { "arc": 200, "radius": 5.5, "damage": 14.0, "duration": 6, "roll": 30 }
}
```

## Timeline

<!-- timeline: Windup 0.8 | Sweep 0.8 | cooldown=8 -->
![Timeline](images/arc_slash-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 80`. It counts every 2nd tick, so `80` is about 8 s, and it starts after the sweep ends.

## Details

- Hits any mob or player the boss may hit, each at most once per cast. Friendly-fire settings apply.
- Starts when the target is within `radius` + 3 blocks.
- The windup is a fixed 8 steps (about 0.8 s). The boss keeps turning to its target during it, and the smoke preview shows during most of it. The arc position and direction are locked when the sweep starts.
- The sweep then takes `duration` steps. At the defaults the whole cast is about 1.6 s.
- The boss stands still and looks at the target while casting (horizontal speed is zeroed).
- The arc is centred on where the boss looked at the start, covering `arc` degrees. It runs from the boss's left side to its right side.
- Targets hit are pushed away from the boss (0.8 horizontal, 0.4 up).
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the sweep ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [melee_slash](melee_slash) · [slam](slam)
