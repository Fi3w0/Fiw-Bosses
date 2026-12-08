<!-- role: Ranged | summary: Waves of red claws race along the ground at the target, ending in a blast. -->
After a short windup the boss sends a series of crimson claws along the ground toward its target. Each one is wider and hits a little harder than the last. When the last claw reaches the end of its path it explodes.

**How players beat it:** Step out of the claw's line or jump it. A claw is aimed when it is launched, so keep moving between claws. Stay away from the last claw's end point, which is where the blast happens.

| | |
|---|---|
| Hits | Players only (creative players take no damage anyway). A claw hits a given player once. |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving, but keeps looking at the target |
| Starts when | Target within `range` + 4 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `damage` | `12.0` | Damage of the first claw. Each next claw adds 20% (claw 2 deals 1.2 times, claw 3 deals 1.4 times). The final blast deals 1.5 times at the centre. Multiplied by the boss's ability damage scale. |
| `range` | `16.0` | How far each claw travels, in blocks. Also sets the start distance (`range` + 4). |
| `clawCount` | `3` | Number of claws. Minimum `1`, lower values are raised to `1`. |
| `clawSpeed` | `1.2` | Blocks each claw moves per step (about 12 blocks a second). Minimum `0.1`, lower values are raised to `0.1`. |
| `explosionRadius` | `5.0` | Radius of the final blast in blocks. Damage and knockback fade to 0 at the edge. |
| `delayBetweenClaws` | `12` | Pause after one claw finishes before the next one launches, in steps. `12` is about 1.2 s. Minimum `1`, lower values are raised to `1`. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "crimson_slash", "cooldownTicks": 140, "params": { "damage": 12, "range": 16, "clawCount": 3, "clawSpeed": 1.2, "explosionRadius": 5, "delayBetweenClaws": 12, "taunt": "&4Taste my claws." } }
```

## Details

- The windup before the first claw is a fixed 15 steps (about 1.5 s).
- Each claw starts from the boss's current position and flies in a straight, flat line toward where the target is at that moment. It does not turn afterwards.
- Claws do not stop at walls or on a hit. They fly their full `range`.
- A claw's hit box is a square of half-width `1.0 + 0.5 x claw number` (1, 1.5, 2 for the first three), from just below the boss's feet height to about 2.8 blocks above it.
- The blast is centred on the end of the last claw's path. Players inside `explosionRadius` take `damage` x 1.5 with a linear fade, and are knocked away (1.8 sideways and 0.8 up at the centre).
- At the defaults the whole cast takes about 8 s.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the blast.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [slash_wave](slash_wave), [fire_arrow](fire_arrow), [charge](charge)
