<!-- role: Ranged | summary: A slow soul orb that weakens the player it hits, heals the boss, and then hunts for more. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss fires a **slow soul orb** at its target. On a hit the player takes damage and Weakness II, and the boss heals. An orb that flies its full range without a hit starts steering toward the nearest player for a while, so a miss is not the end.

<!-- diagram: projectile range=20 blast=1 label="soul orb" -->
![Hit area](images/essence_absorption-area.svg)

> [!TIP]
> **How players beat it:** the orb is slow. Sidestep it, and keep moving afterwards, because once it passes its range it turns toward you slowly (at most 5 degrees per step). Walls do not stop it.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `projectileSpeed` | `0.35` | 0.25 to 0.8 | Blocks the orb moves each step (about 3.5 blocks a second). Slow orbs are easy to dodge but give the homing phase more time to catch up. At least `0.05`, lower values are raised to `0.05`. |
| `healAmount` | `6.0` | 3 to 15 | Health the boss recovers when the orb hits, in HP (2 HP is one heart). The boss's maximum health is never exceeded. At least `0`, lower values are raised to `0`. |
| `damage` | `8.0` | 4 to 14 | Damage to the player hit. It ignores armor. Multiplied by the boss's ability damage scale. |
| `weaknessDuration` | `120` | 80 to 200 | Length of Weakness II on the player hit, in real ticks. `120` is 6 s. At least `1`, lower values are raised to `1`. |
| `searchDuration` | `80` | 40 to 140 | How long the orb homes in after its range ends, in steps. `80` is about 8 s. `0` or less means no homing. |
| `range` | `20.0` | 12 to 30 | Two uses: the target must be within this distance to start, and the orb flies this many blocks in a straight line before it starts homing in. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "essence_absorption", "cooldownTicks": 200 }
```

**Sluggish soul** for an early phase: slow, small heal, short homing.

```json
{
  "type": "essence_absorption",
  "cooldownTicks": 260,
  "params": { "projectileSpeed": 0.25, "healAmount": 3, "searchDuration": 40, "damage": 5 }
}
```

**Soul hunter** for the last phase: faster, bigger heal, long homing.

```json
{
  "type": "essence_absorption",
  "cooldownTicks": 160,
  "params": {
    "projectileSpeed": 0.6, "healAmount": 12, "damage": 11,
    "weaknessDuration": 180, "searchDuration": 130
  }
}
```

## Timeline

<!-- timeline: Windup 1.5 | Straight flight 5.7 | Homing 8 | cooldown=20 -->
![Timeline](images/essence_absorption-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 200`. It counts every 2nd tick, so `200` is about 20 s, and it starts after the orb ends. A hit ends the ability early.

## Details

- Hits one player at a time (the first one the orb touches), not creative or spectator.
- Starts when the target is within `range` blocks. The boss keeps moving, but keeps looking at the target during the windup.
- The windup is a fixed 15 steps (about 1.5 s). The orb is then aimed at the target's body and flies straight.
- The orb checks for players in a box 1 block wide. The first player it touches takes the hit. The hit ends the ability.
- At the defaults the straight flight takes about 5.7 s, then up to 8 s of homing. The homing turns toward the nearest valid player within 15 blocks of the orb (not just the boss's target), 5 degrees at most per step.
- If no player is near, the orb keeps flying in its last direction until the search time ends.
- The boss heals the full `healAmount` on every hit.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the orb ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [heal](heal) · [sacrifice_minion](sacrifice_minion)
