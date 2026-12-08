<!-- role: Control | summary: Ties the nearest players to the boss with a pulling soul chain. Straying too far snaps it for damage. -->
The boss ties soul chains to the nearest players. Each chain pulls the player toward the boss and pulses damage. If a player gets too far away, the chain snaps, hurts them and yanks them back.

**How players beat it:** Stay close to the boss, inside `breakDistance`. Be careful at the start: any player already farther than `breakDistance` is snapped immediately.

| | |
|---|---|
| Hits | Survival and adventure players tied to the boss. Friendly-fire settings do not apply. |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a living target and at least one survival or adventure player is within `targetRadius` |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `targetRadius` | `22.0` | Players are chosen from a box this many blocks out from the boss in every direction (a cube, not a sphere). |
| `breakDistance` | `16.0` | A tethered player at or beyond this distance from the boss snaps the chain. Values under 1 are treated as 1 in the pull formula. |
| `pullStrength` | `0.16` | Pull toward the boss each step, scaled up to this at `breakDistance`. `0` = no pull. |
| `pulseDamage` | `2.0` | Magic damage per pulse. `0` or less = no pulses. |
| `snapDamage` | `8.0` | Magic damage when a chain snaps. |
| `durationTicks` | `90` | How long the tether lasts, about 9 s. |
| `damageInterval` | `20` | Time between pulses, about 2 s. `0` or less = no pulses. |
| `maxTargets` | `2` | How many players are tied: the nearest ones. Use 1 or more. `0` means it never starts, and a negative number raises an error. |

This ability has no `taunt` setting.

## Example

```json
{ "type": "soul_tether", "cooldownTicks": 240, "params": { "maxTargets": 2, "breakDistance": 14, "pulseDamage": 3, "snapDamage": 10 } }
```

## Details

- **Timing at the defaults:** it lasts about 9 s with a pulse about every 2 s. The ability ends early if every tethered player is gone or snapped.
- **Default trap:** `targetRadius` (22) is larger than `breakDistance` (16), so players between 16 and 22 blocks away snap at once. Raise `breakDistance` or lower `targetRadius` if you do not want that.
- **Pull:** each step the player is pushed toward the boss horizontally by `pullStrength` times `distance / breakDistance` (at most 1).
- **Snap:** the player takes `snapDamage`, is thrown toward the boss (1.1 horizontal, 0.45 up) and is released from the tether. Chains that last the whole duration do not snap on expiry.
- **Dropped players:** a player who dies or goes creative or spectator is released.
- **Cooldown:** starts when the ability ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [gravity_well](gravity_well), [Factions](Factions)
