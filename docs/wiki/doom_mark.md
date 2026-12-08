<!-- role: Marks | summary: Puts a ticking ring over one player. It hurts them only if the boss can see them when it ends. -->
![role: Marks](https://img.shields.io/badge/role-Marks-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: real ticks](https://img.shields.io/badge/timing-real%20ticks-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **marks one player** with a ring over their head and a ticking sound that speeds up. It marks the boss's target if that is a valid player in range, otherwise a random one. When the countdown ends, the mark goes off only if the boss can see the player and the player is within `range` x 1.5.

<!-- diagram: marks radius=24 count=1 label="mark" -->
![Hit area](images/doom_mark-area.svg)

> [!TIP]
> **How players beat it:** break line of sight with a wall or pillar, or get far enough away, before the countdown ends. Only the final moment counts, so stepping back into view just before the end still gets you hit.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `range` | `24.0` | 16 to 36 | How far from the boss a player can be marked. The mark detonates up to 1.5 times this far. |
| `delayTicks` | `60` | 40 to 100 | Countdown before the mark goes off, real ticks, so `60` is 3 s. Longer gives more time to find cover. At least 1. |
| `damage` | `20.0` | 10 to 30 | Magic damage when it goes off. Ability multipliers apply. |
| `warnMessage` | none | | Optional chat message to the marked player, for example `"&4Break line of sight!"`. |
| `escapeMessage` | `&7The mark fades.` | | Sent to the player when the mark fades. An empty string sends nothing. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the mark is placed. `&` colour codes work. |

## Examples

**Default, with a taunt.**

```json
{ "type": "doom_mark", "cooldownTicks": 240, "params": { "taunt": "&4You cannot hide." } }
```

**Fair warning** for an early phase: long countdown, a hint, less damage.

```json
{
  "type": "doom_mark",
  "cooldownTicks": 300,
  "params": { "delayTicks": 90, "damage": 12, "warnMessage": "&4Break line of sight!" }
}
```

**Execution** for the last phase: short countdown and a deadly hit.

```json
{
  "type": "doom_mark",
  "cooldownTicks": 180,
  "params": { "range": 32, "delayTicks": 45, "damage": 28, "escapeMessage": "" }
}
```

## Timeline

<!-- timeline: Countdown 3 | cooldown=24 -->
![Timeline](images/doom_mark-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 240`. This ability counts real ticks (`20` = 1 s), but `cooldownTicks` counts every 2nd tick like every ability, so `240` is about 24 s. The cooldown starts once the mark resolves.

## Details

- **Who is hit:** one player at a time: a survival or adventure player. Friendly-fire settings apply.
- **Starts when:** a valid player is within `range` blocks. The boss does not need a target and no line of sight is needed to start. It keeps moving and fighting during the countdown.
- **Real ticks:** `delayTicks` counts real game ticks, so `20` is 1 s. The usual doubling does not apply.
- **Who is picked:** the boss's target if it is a valid player in range, otherwise a random valid player in range.
- **The check:** only the last moment counts. At the end, the mark detonates if the player is within `range` x 1.5 of the boss and the boss has line of sight to them. Otherwise it fades with `escapeMessage`.
- **Damage:** magic, so armor is ignored, but Resistance and Protection still reduce it.
- **Dropped marks:** the mark ends silently (no damage, no message) if the player dies, respawns, logs out, changes dimension, or switches to creative or spectator.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [curse_bomb](curse_bomb) · [Factions](Factions)
