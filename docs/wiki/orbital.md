<!-- role: Area | summary: Glowing orbs circle the boss and hurt any player they touch. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

A ring of glowing orbs **spins around the boss** for several seconds. Any player the orbs touch is hurt. The boss keeps walking and fighting while they spin, so the orbs follow it into melee and punish anyone who stays close.

<!-- diagram: circle radius=3 label="orbs" -->
![Hit area](images/orbital-area.svg)

> [!TIP]
> **How players beat it:** stay out of the ring (`radius` plus about 1 block) or fight from range. The orbs only exist while the boss still has a target, so breaking its aggro ends them early.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `count` | `3` | 2 to 6 | Number of orbs, spaced evenly around the circle. More orbs leave smaller gaps. At least `1`, lower values are raised to `1`. |
| `radius` | `3.0` | 2 to 5 | Orbit radius in blocks, measured from the boss. A bigger ring keeps melee players farther away but is easy to walk around. |
| `damage` | `6.0` | 3 to 10 | Damage per hit, reduced by armor. Multiplied by the boss's ability damage scale. |
| `duration` | `100` | 60 to 160 | How long the orbs last, in steps. `100` is about 10 s. |
| `speed` | `8.0` | 5 to 15 | Degrees the ring turns each step. `8` is about 80 degrees a second, a full turn in about 4.5 s. Faster is harder to slip through. Negative values spin it the other way. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test in your arena.

```json
{ "type": "orbital", "cooldownTicks": 180, "params": { "taunt": "&dThe stars circle me." } }
```

**Two orbs** for an early phase: wide gaps, short, low damage.

```json
{
  "type": "orbital",
  "cooldownTicks": 240,
  "params": { "count": 2, "damage": 4.0, "duration": 70, "speed": 6.0 }
}
```

**Whirling guard** for the last phase: many fast orbs for a long time.

```json
{
  "type": "orbital",
  "cooldownTicks": 160,
  "params": { "count": 5, "radius": 3.5, "damage": 5.0, "duration": 130, "speed": 9.0 }
}
```

## Timeline

<!-- timeline: Orbs 10 | cooldown=18 -->
![Timeline](images/orbital-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 180`. It counts every 2nd tick, so `180` is about 18 s, and it starts after the orbs vanish.

## Details

- Hits players only (creative players take no damage anyway). It does not check friendly-fire settings.
- Starts when the boss has a living target (no distance limit). The boss keeps moving and fighting.
- Each orb is shown with particles and hits with a box 2 blocks wide and 2.5 tall, from the boss's feet height up, around its position. A player touching two orbs in the same step is hurt once.
- Damage is tried every step an orb overlaps a player, so the player's normal hit cooldown decides how often it lands (roughly twice a second).
- It stops early if the boss loses its target. A small burst and a glass sound play at the end.
- The ability holds no movement or look locks, so it runs alongside other abilities.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the orbs vanish.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [tracking_orb](tracking_orb) · [guardian_shield](guardian_shield)
