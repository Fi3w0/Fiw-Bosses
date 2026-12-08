<!-- role: Melee | summary: A telegraphed blade sweep in front of the boss that hits everything it passes. -->
The boss stops, turns to face its target and shows a smoke arc for under a second. Then a blade sweeps along that arc from the boss's left to its right and hurts everything it passes through. Stack several with different `roll` values for a cross-slash combo.

**How players beat it:** Watch the smoke preview and leave the arc, or get behind the boss. The arc is locked the moment the sweep begins, so moving out during the sweep works. You can also stand outside `radius` plus `hitRadius`.

| | |
|---|---|
| Hits | Any mob or player the boss may hit, each at most once per cast. Friendly-fire settings apply. |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still and looks at the target (horizontal speed is zeroed) |
| Starts when | Target within `radius` + 3 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `arc` | `180.0` | Total sweep angle in degrees. `360` is a full circle. No clamp. |
| `radius` | `4.5` | Distance of the arc from the boss, in blocks. Also sets the start distance (`radius` + 3). No clamp. |
| `damage` | `12.0` | Damage per entity hit. Multiplied by the boss's ability damage scale (phase and variant multipliers). |
| `duration` | `8` | Length of the sweep in steps. `8` is about 0.8 s. Minimum `1`, lower values are raised to `1`. |
| `points` | `28` | Number of sample points along the arc, `points + 1` in all. More points make a smoother arc and leave fewer gaps for targets to slip through. Keep it at `1` or more, `0` breaks the maths. |
| `yOffset` | `1.1` | Height of the arc above the boss's feet, in blocks. |
| `height` | `1.0` | How much the arc bulges upward at its middle, in blocks. |
| `roll` | `0.0` | Tilts the arc in degrees. Positive raises the right end (the end of the sweep) and lowers the left start. Negative does the opposite. |
| `hitRadius` | `1.2` | Hit box half-width around each sample point. The box is `hitRadius` wide to each side and `hitRadius` + 0.5 tall up and down. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{
  "type": "arc_slash",
  "cooldownTicks": 50,
  "params": {
    "arc": 170, "radius": 4.5, "damage": 10.0,
    "duration": 9, "roll": 12,
    "taunt": "&7...one strike."
  }
}
```

## Details

- The windup is a fixed 8 steps (about 0.8 s). The boss keeps turning to its target during it, and the smoke preview shows during most of it. The arc position and direction are locked when the sweep starts.
- The sweep then takes `duration` steps. At the defaults the whole cast is about 1.6 s.
- The arc is centred on where the boss looked at the start, covering `arc` degrees. It runs from the boss's left side to its right side.
- Targets hit are pushed away from the boss (0.8 horizontal, 0.4 up).
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the sweep ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [melee_slash](melee_slash), [slam](slam)
