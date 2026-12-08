<!-- role: Area | summary: A low-health channel that ends in a huge wither blast unless players hurt the boss enough to interrupt it. -->
When the boss is badly hurt it stops and channels for several seconds while a ring of soul particles grows to the full blast radius. If the channel finishes, a huge blast hits everything in range with heavy magic damage, knockback and Wither. If players deal enough damage during the channel, it is cancelled.

**How players beat it:** Burst the boss down during the channel. Losing `interruptDamage` health since the cast began cancels it with no blast. Otherwise get out of the radius before the channel ends.

| | |
|---|---|
| Hits | Any mob the boss may hit, including creative players (they take no damage). Friendly-fire settings apply. |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still and turns to face the target |
| Starts when | The boss is at or below `belowPercent` health and the target is within `radius` + 8 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `belowPercent` | `0.25` | Health fraction at or below which it can start. `0.25` = 25%. `1.0` or more = always. |
| `channelTicks` | `80` | Channel time before the blast, about 8 s. `0` blasts on the first step. |
| `radius` | `18.0` | Blast radius in blocks (a sphere around the boss). |
| `damage` | `24.0` | Magic damage to each victim. Ability multipliers apply. `0` or less = no damage. |
| `knockback` | `2.2` | Horizontal push away from the boss. A 0.45 upward push is always added. |
| `interruptDamage` | `14.0` | Health the boss must lose during the channel to cancel it. `0` or less = it cannot be interrupted. |
| `witherDuration` | `120` | Wither II time in game ticks, so `120` is 6 s. `0` or less = no Wither. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the channel starts. `&` colour codes work. |

## Example

```json
{ "type": "last_breath", "cooldownTicks": 600, "params": { "belowPercent": 0.3, "channelTicks": 80, "damage": 24, "interruptDamage": 20, "taunt": "&4Witness my last breath!" } }
```

## Details

- **Timing at the defaults:** the channel is about 8 s, the blast comes right after, and the ability ends about 1 s later. The cooldown starts then.
- **Interrupt rule:** each step the game compares the boss's health now with its health when the cast started. Any source counts, not only players, and healing offsets the loss. When the loss reaches `interruptDamage` the channel stops with a smoke puff. The cooldown still starts.
- **Reaching it again:** because `belowPercent` is a health fraction, the boss will try again after the cooldown for as long as it stays low.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases), [Factions](Factions)
