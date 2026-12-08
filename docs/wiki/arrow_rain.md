<!-- role: Ranged | summary: Marks a patch of ground, then drops a volley of arrows from the sky onto it. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: vanilla](https://img.shields.io/badge/damage-vanilla%20projectile-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

An orange ring appears on the ground around the target's position. A few seconds later **real arrows fall from high above** that ring. The boss keeps moving while it casts, so it can pressure players from two sides at once.

<!-- diagram: zone radius=8 label="arrow rain" -->
![Hit area](images/arrow_rain-area.svg)

> [!TIP]
> **How players beat it:** leave the ring during the warning. The ring does not follow you. A solid roof also stops the arrows, since they are normal arrows.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `8.0` | 5 to 12 | Radius of the rain zone and of the warning ring, in blocks. |
| `arrowCount` | `20` | 12 to 40 | Total arrows in the volley. More arrows leave fewer safe spots inside the ring. At least `1`, lower values are raised to `1`. |
| `height` | `20.0` | 12 to 30 | How far above the target's feet the arrows start, in blocks. |
| `damage` | `8.0` | 2 to 8 | Base damage of each arrow. Arrows fall fast (2.5 blocks per tick at the start), so the damage you actually take is about 2.5 times this value. Not scaled by the boss's ability damage scale. Keep it low. |
| `warnTicks` | `40` | 25 to 60 | Warning time before the first arrow, in steps. `40` is about 4 s. |
| `rainTicks` | `30` | 15 to 50 | Time the arrows are spread over, in steps. `30` is about 3 s. `0` or less drops them all in one step. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "arrow_rain", "cooldownTicks": 150 }
```

**Light drizzle** for an early phase: few arrows, long warning, low damage.

```json
{
  "type": "arrow_rain",
  "cooldownTicks": 200,
  "params": { "arrowCount": 12, "damage": 4, "warnTicks": 55 }
}
```

**Downpour** for the last phase: a big zone full of arrows, short warning.

```json
{
  "type": "arrow_rain",
  "cooldownTicks": 110,
  "params": { "radius": 11, "arrowCount": 36, "damage": 5, "warnTicks": 28, "rainTicks": 40 }
}
```

## Timeline

<!-- timeline: Warning 4 | Rain 3 | cooldown=15 -->
![Timeline](images/arrow_rain-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 150`. It counts every 2nd tick, so `150` is about 15 s, and it starts after the rain ends.

## Details

- Hits any mob or player the arrows land on, except the boss itself. Friendly-fire settings apply to the boss's minions. Damage is arrow (projectile) damage, so armor applies. It is not magic.
- Starts when the boss has a living target (no distance limit). The boss keeps moving but keeps looking at the target.
- The zone is the target's position when the cast starts and does not move afterwards.
- Arrows spawn at a random point inside the circle, spread over the rain time (with the defaults about one per step, so the volley is over in about 2 s). The arrows cannot be picked up.
- They start with a fast downward speed and are then affected by normal arrow gravity.
- Arrows are owned by the boss, so they never hurt it.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the rain ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [ranged_projectile](ranged_projectile) · [meteor](meteor)
