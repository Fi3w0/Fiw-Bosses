<!-- role: Control | summary: Traps players in a ring of bone particles that slows them and hurts anyone who crosses the wall. -->
The boss traps players in a ring of bone particles around the spot where they stood when it was cast. The cage does not follow them. Caged players are slowed, and anyone who walks, sprints, pearls or is knocked past the wall is pushed back inside and hurt.

**How players beat it:** Stay inside and fight. Crossing the wall only costs health. The boss can walk in and out, so it can be hit from inside. Wait for the cage to expire.

| | |
|---|---|
| Hits | Survival and adventure players, up to `maxTargets` per cast. Friendly-fire settings apply. |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving and fighting, and walks in and out freely |
| Starts when | A survival or adventure player is within `range` blocks. The boss does not need a target. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `range` | `16.0` | Players within this many blocks of the boss can be caged. |
| `radius` | `2.5` | Cage radius in blocks. At least 1. |
| `durationTicks` | `80` | How long the cages last, `80` is 4 s. At least 1. |
| `wallDamage` | `4.0` | Magic damage each time a player is pushed back in, at most once per 10 ticks per player. Ability multipliers apply. `0` = none. |
| `slowness` | `1` | Slowness level minus 1. `0` = Slowness I, `1` = Slowness II. Below `0` = no slowness. |
| `maxTargets` | `1` | Players caged per cast. At least 1. The boss's target first, then the nearest. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when it casts. `&` colour codes work. |

## Example

```json
{ "type": "bone_cage", "cooldownTicks": 220, "params": { "maxTargets": 2, "radius": 3, "wallDamage": 5 } }
```

## Details

- **Real ticks:** `durationTicks` counts real game ticks, so `20` is 1 s. The usual doubling does not apply. `cooldownTicks` still counts every 2nd tick, so `220` is about 22 s.
- **No height limit:** the particles stop about 3 blocks up, but the wall has no height limit, so jumping or flying does not get you out.
- **Pushing back:** a player outside the wall is moved back just inside it and loses their outward speed. A player on a mount is dismounted.
- **Early release:** a cage breaks if its player dies, logs out, changes dimension, or switches to creative or spectator. All cages break when the boss dies or the time runs out.
- **Cooldown:** starts when the cages end.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [soul_tether](soul_tether), [Factions](Factions)
