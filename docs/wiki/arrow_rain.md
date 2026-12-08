<!-- role: Ranged | summary: Marks a patch of ground, then drops a volley of arrows from the sky onto it. -->
An orange ring appears on the ground around the target's position. A few seconds later real arrows fall from high above that ring. The boss keeps moving while it casts.

**How players beat it:** Leave the ring during the warning. The ring does not follow you. A solid roof also stops the arrows, since they are normal arrows.

| | |
|---|---|
| Hits | Any mob or player the arrows land on, except the boss itself. Friendly-fire settings apply to the boss's minions. |
| Damage | Arrow (projectile) damage, armor applies. Not magic. |
| Boss while casting | Keeps moving, but keeps looking at the target |
| Starts when | The boss has a living target (no distance limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `8.0` | Radius of the rain zone and of the warning ring, in blocks. |
| `arrowCount` | `20` | Total arrows in the volley. `0` or less drops none. |
| `height` | `20.0` | How far above the target's feet the arrows start, in blocks. |
| `damage` | `8.0` | Base damage of each arrow. Arrows fall fast (2.5 blocks per tick at the start), so the damage you actually take is about 2.5 times this value. Not scaled by the boss's ability damage scale. |
| `warnTicks` | `40` | Warning time before the first arrow, in steps. `40` is about 4 s. |
| `rainTicks` | `30` | Time the arrows are spread over, in steps. `30` is about 3 s. `0` or less drops them all in one step. |

## Example

```json
{ "type": "arrow_rain", "cooldownTicks": 150, "params": { "radius": 8, "arrowCount": 20, "height": 20, "damage": 8, "warnTicks": 40, "rainTicks": 30 } }
```

## Details

- The zone is the target's position when the cast starts and does not move afterwards.
- Arrows spawn at a random point inside the circle, spread over the rain time (with the defaults about one per step, so the volley is over in about 2 s). The arrows cannot be picked up.
- They start with a fast downward speed and are then affected by normal arrow gravity.
- Arrows are owned by the boss, so they never hurt it.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the rain ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [ranged_projectile](ranged_projectile), [meteor](meteor)
