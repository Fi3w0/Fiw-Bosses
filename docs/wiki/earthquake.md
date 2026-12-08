<!-- role: Area | summary: Stomps, then a crack runs along the ground toward the target and launches players. -->
The boss stomps, then a crack runs along the ground toward its target and launches every player it passes under. The direction is locked when the stomp ends, so players can sidestep it. The crack climbs 1-block steps, follows drops of up to 4 blocks, and stops at taller walls, deeper drops or unloaded chunks. No blocks are changed.

**How players beat it:** Watch the stomp and step out of the line before the crack starts moving, then keep to the side. The crack only goes where it was aimed.

| | |
|---|---|
| Hits | Survival and adventure players, each at most once per cast. Creative and spectator players, and anyone the boss's friendly-fire settings protect, are ignored. |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still and does not attack until the crack ends (about 4 s at the defaults). The cast fails if the boss is not standing near the ground. |
| Starts when | Target within `range` blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `range` | `20.0` | The target must be within this many blocks of the boss to start the cast. |
| `length` | `16.0` | How far the crack travels, in blocks. |
| `width` | `3.0` | Players within half this distance of the crack are hit. Must be above 0. |
| `speed` | `0.4` | Blocks the crack moves per tick. At least `0.05`. |
| `windupTicks` | `40` | Stomp before the crack starts, `40` is 2 s. At least 1. |
| `damage` | `8.0` | Damage per player as a normal mob attack, so armor applies. Ability multipliers apply. `0` = launch only. |
| `launchPower` | `0.9` | Upward launch speed. The player keeps their sideways speed. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the stomp starts. `&` colour codes work. |

## Example

```json
{ "type": "earthquake", "cooldownTicks": 160, "params": { "length": 20, "damage": 9, "taunt": "&6The ground splits!" } }
```

## Details

- **Real ticks:** this ability counts real game ticks, so `20` is 1 s. The usual doubling does not apply. `cooldownTicks` still counts every 2nd tick, so `160` is about 16 s.
- **Timing at the defaults:** the stomp lasts 2 s, and the crack covers 16 blocks at 0.4 blocks per tick in about 2 s, so the cast takes about 4 s. The cooldown starts then.
- **Aim:** the direction is chosen when the stomp ends, not when it begins.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases), [Factions](Factions)
