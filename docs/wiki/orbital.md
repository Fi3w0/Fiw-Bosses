<!-- role: Area | summary: Glowing orbs circle the boss and hurt any player they touch. -->
A ring of glowing orbs spins around the boss for several seconds. Any player the orbs touch is hurt. The boss keeps walking and fighting while they spin, so the orbs follow it into melee.

**How players beat it:** Stay out of the ring (`radius` plus about 1 block) or fight from range. The orbs only exist while the boss still has a target, so breaking its aggro ends them early.

| | |
|---|---|
| Hits | Players only (creative players take no damage anyway). It does not check friendly-fire settings. |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a living target (no distance limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `count` | `3` | Number of orbs, spaced evenly around the circle. `0` or less shows nothing and hits nothing. |
| `radius` | `3.0` | Orbit radius in blocks, measured from the boss. |
| `damage` | `6.0` | Damage per hit. Multiplied by the boss's ability damage scale. |
| `duration` | `100` | How long the orbs last, in steps. `100` is about 10 s. |
| `speed` | `8.0` | Degrees the ring turns each step. `8` is about 80 degrees a second, a full turn in about 4.5 s. Negative values spin it the other way. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{
  "type": "orbital",
  "cooldownTicks": 180,
  "params": { "count": 5, "radius": 3.5, "damage": 5.0, "duration": 130, "speed": 9.0 }
}
```

## Details

- Each orb is shown with particles and hits with a box 2 blocks wide and 2.5 tall, from the boss's feet height up, around its position. A player touching two orbs in the same step is hurt once.
- Damage is tried every step an orb overlaps a player, so the player's normal hit cooldown decides how often it lands (roughly twice a second).
- It stops early if the boss loses its target. A small burst and a glass sound play at the end.
- The ability holds no movement or look locks, so it runs alongside other abilities.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the orbs vanish.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [tracking_orb](tracking_orb), [guardian_shield](guardian_shield)
