<!-- role: Control | summary: Ties the nearest players to the boss with a pulling soul chain. Straying too far snaps it for damage. -->
![role: Control](https://img.shields.io/badge/role-Control-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **ties soul chains to the nearest players**. Each chain pulls the player toward the boss and pulses damage. If a player gets too far away, the chain snaps, hurts them and yanks them back.

<!-- diagram: tether radius=22 count=2 label="tether" -->
![Hit area](images/soul_tether-area.svg)

> [!TIP]
> **How players beat it:** stay close to the boss, inside `breakDistance`. Be careful at the start: any player already farther than `breakDistance` is snapped immediately.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `targetRadius` | `22.0` | 12 to 24 | Players are chosen from a box this many blocks out from the boss in every direction (a cube, not a sphere). |
| `breakDistance` | `16.0` | 10 to 24 | A tethered player at or beyond this distance from the boss snaps the chain. Lower keeps players on a short leash. Values under 1 are treated as 1 in the pull formula. |
| `pullStrength` | `0.16` | 0.08 to 0.35 | Pull toward the boss each step, scaled up to this at `breakDistance`. `0` means no pull. |
| `pulseDamage` | `2.0` | 1 to 5 | Magic damage per pulse. `0` or less means no pulses. |
| `snapDamage` | `8.0` | 4 to 16 | Magic damage when a chain snaps. |
| `durationTicks` | `90` | 60 to 140 | How long the tether lasts, about 9 s. |
| `damageInterval` | `20` | 10 to 30 | Time between pulses, about 2 s. `0` or less means no pulses. |
| `maxTargets` | `2` | 1 to 4 | How many players are tied: the nearest ones. At least 1. |

This ability has no `taunt` setting.

## Examples

**Default.** Mind the trap in Details: set `targetRadius` at or below `breakDistance` if you do not want instant snaps.

```json
{ "type": "soul_tether", "cooldownTicks": 240 }
```

**Gentle leash** for an early phase: no instant snaps, short and soft.

```json
{
  "type": "soul_tether",
  "cooldownTicks": 300,
  "params": { "targetRadius": 16, "breakDistance": 16, "durationTicks": 70, "pulseDamage": 1, "snapDamage": 5 }
}
```

**Iron chains** for the last phase: many targets, short leash, big snap.

```json
{
  "type": "soul_tether",
  "cooldownTicks": 200,
  "params": {
    "targetRadius": 20, "maxTargets": 4, "breakDistance": 12, "pullStrength": 0.25,
    "pulseDamage": 3, "snapDamage": 12, "durationTicks": 120, "damageInterval": 15
  }
}
```

## Timeline

<!-- timeline: Tether 9 | cooldown=24 -->
![Timeline](images/soul_tether-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 240`. It starts when the ability ends, which can be earlier than 9 s if every tethered player is gone or snapped.

## Details

- **Who is hit:** survival and adventure players tied to the boss. Friendly-fire settings do not apply.
- **Starts when:** the boss has a living target and at least one survival or adventure player is within `targetRadius`. The boss keeps moving and fighting.
- **Timing at the defaults:** it lasts about 9 s with a pulse about every 2 s. The ability ends early if every tethered player is gone or snapped.
- **Pull:** each step the player is pushed toward the boss horizontally by `pullStrength` times `distance / breakDistance` (at most 1).
- **Snap:** the player takes `snapDamage`, is thrown toward the boss (1.1 horizontal, 0.45 up) and is released from the tether. Chains that last the whole duration do not snap on expiry.
- **Dropped players:** a player who dies or goes creative or spectator is released.

> [!WARNING]
> `targetRadius` (22) is larger than `breakDistance` (16) by default, so players between 16 and 22 blocks away snap at once. Raise `breakDistance` or lower `targetRadius` if you do not want that.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [gravity_well](gravity_well) · [Factions](Factions)
