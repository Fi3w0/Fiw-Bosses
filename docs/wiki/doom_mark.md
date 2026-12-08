<!-- role: Marks | summary: Puts a ticking ring over one player. It hurts them only if the boss can see them when it ends. -->
The boss marks one player with a ring over their head and a ticking sound that speeds up. It marks the boss's target if that is a valid player in range, otherwise a random one. When the countdown ends, the mark goes off only if the boss can see the player and the player is within `range` x 1.5.

**How players beat it:** Break line of sight with a wall or pillar, or get far enough away, before the countdown ends. Only the final moment counts, so stepping back into view just before the end still gets you hit.

| | |
|---|---|
| Hits | One player at a time: a survival or adventure player. Friendly-fire settings apply. |
| Damage | Magic, ignores armor (Resistance and Protection still reduce it) |
| Boss while casting | Keeps moving and fighting during the countdown |
| Starts when | A valid player is within `range` blocks. The boss does not need a target and no line of sight is needed to start. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `range` | `24.0` | How far from the boss a player can be marked. |
| `delayTicks` | `60` | Countdown before the mark goes off, `60` is 3 s. At least 1. |
| `damage` | `20.0` | Magic damage when it goes off. Ability multipliers apply. |
| `warnMessage` | none | Optional chat message to the marked player, for example `"&4Break line of sight!"`. |
| `escapeMessage` | `&7The mark fades.` | Sent to the player when the mark fades. An empty string sends nothing. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the mark is placed. `&` colour codes work. |

## Example

```json
{ "type": "doom_mark", "cooldownTicks": 240, "params": { "delayTicks": 80, "damage": 24, "taunt": "&4You cannot hide." } }
```

## Details

- **Real ticks:** `delayTicks` counts real game ticks, so `20` is 1 s. The usual doubling does not apply. `cooldownTicks` still counts every 2nd tick, so `240` is about 24 s.
- **Who is picked:** the boss's target if it is a valid player in range, otherwise a random valid player in range.
- **The check:** only the last moment counts. At the end, the mark detonates if the player is within `range` x 1.5 of the boss and the boss has line of sight to them. Otherwise it fades with `escapeMessage`.
- **Dropped marks:** the mark ends silently (no damage, no message) if the player dies, respawns, logs out, changes dimension, or switches to creative or spectator.
- **Cooldown:** starts once the mark resolves.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [curse_bomb](curse_bomb), [Factions](Factions)
