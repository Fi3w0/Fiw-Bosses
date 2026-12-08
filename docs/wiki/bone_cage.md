<!-- role: Control | summary: Traps players in a ring of bone particles that slows them and hurts anyone who crosses the wall. -->
![role: Control](https://img.shields.io/badge/role-Control-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: real ticks](https://img.shields.io/badge/timing-real%20ticks-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **traps players in a ring of bone particles** around the spot where they stood when it was cast. The cage does not follow them. Caged players are slowed, and anyone who walks, sprints, pearls or is knocked past the wall is pushed back inside and hurt.

<!-- diagram: circle radius=2.5 at=target label="cage" -->
![Hit area](images/bone_cage-area.svg)

> [!TIP]
> **How players beat it:** stay inside and fight. Crossing the wall only costs health. The boss can walk in and out, so it can be hit from inside. Wait for the cage to expire.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `range` | `16.0` | 10 to 28 | Players within this many blocks of the boss can be caged. |
| `radius` | `2.5` | 2 to 5 | Cage radius in blocks. A small cage pins the player in place, a large one lets them move. At least 1. |
| `durationTicks` | `80` | 40 to 160 | How long the cages last, real ticks, so `80` is 4 s. At least 1. |
| `wallDamage` | `4.0` | 2 to 8 | Magic damage each time a player is pushed back in, at most once per 10 ticks per player. Ability multipliers apply. `0` means none. |
| `slowness` | `1` | 0 to 2 | Slowness level minus 1. `0` is Slowness I, `1` is Slowness II. Below `0` means no slowness. |
| `maxTargets` | `1` | 1 to 4 | Players caged per cast. The boss's target first, then the nearest. At least 1. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when it casts. `&` colour codes work. |

## Examples

**Default, with a taunt.**

```json
{ "type": "bone_cage", "cooldownTicks": 220, "params": { "taunt": "&fNo escape." } }
```

**Loose pen** for an early phase: short, roomy, weak wall.

```json
{
  "type": "bone_cage",
  "cooldownTicks": 280,
  "params": { "radius": 4, "durationTicks": 60, "wallDamage": 2, "slowness": 0 }
}
```

**Prison** for the last phase: several players, long, tight and painful.

```json
{
  "type": "bone_cage",
  "cooldownTicks": 180,
  "params": { "maxTargets": 3, "radius": 2, "durationTicks": 120, "wallDamage": 7, "slowness": 2 }
}
```

## Timeline

<!-- timeline: Cage 4 | cooldown=22 -->
![Timeline](images/bone_cage-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 220`. This ability counts real ticks (`20` = 1 s), but `cooldownTicks` counts every 2nd tick like every ability, so `220` is about 22 s. The cooldown starts when the cages end.

## Details

- **Who is hit:** survival and adventure players, up to `maxTargets` per cast. Friendly-fire settings apply.
- **Starts when:** a survival or adventure player is within `range` blocks. The boss does not need a target. It keeps moving and fighting, and walks in and out of the cage freely.
- **Real ticks:** `durationTicks` counts real game ticks, so `20` is 1 s. The usual doubling does not apply.
- **No height limit:** the particles stop about 3 blocks up, but the wall has no height limit, so jumping or flying does not get you out.
- **Pushing back:** a player outside the wall is moved back just inside it and loses their outward speed. A player on a mount is dismounted.
- **Early release:** a cage breaks if its player dies, logs out, changes dimension, or switches to creative or spectator. All cages break when the boss dies or the time runs out.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [soul_tether](soul_tether) · [Factions](Factions)
