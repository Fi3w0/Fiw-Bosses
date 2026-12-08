<!-- role: Marks | summary: Marks the nearest players with Glowing, then each mark explodes where the player is standing. -->
The boss marks the nearest players. They glow and a ring of soul particles grows around their feet. When the timer ends, a blast goes off centred on each marked player, wherever they have moved to.

**How players beat it:** Do not stand next to a marked player. Marked players should run away from the group, since the blast follows them and hurts everyone in its radius.

| | |
|---|---|
| Hits | Survival and adventure players in each blast. Friendly-fire settings do not apply. |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a living target and at least one survival or adventure player is within `targetRadius` |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `targetRadius` | `24.0` | Players are chosen from a box this many blocks out from the boss in every direction (a cube, not a sphere). |
| `blastRadius` | `4.0` | Radius of each blast around its marked player, in blocks. |
| `damage` | `9.0` | Magic damage to each player in a blast. Ability multipliers apply. |
| `knockback` | `0.8` | Horizontal push away from the blast centre. A 0.35 upward push is always added. |
| `markTicks` | `60` | Time from the mark to the blast, about 6 s. |
| `maxTargets` | `2` | How many players are marked: the nearest ones. Use 1 or more. `0` means it never starts, and a negative number raises an error. |
| `hitMarkedPlayer` | `true` | `false` makes a marked player immune to their own blast. Other marked players' blasts still hit them. |

This ability has no `taunt` setting.

## Example

```json
{ "type": "curse_bomb", "cooldownTicks": 260, "params": { "maxTargets": 2, "markTicks": 60, "blastRadius": 4, "damage": 9 } }
```

## Details

- **Timing at the defaults:** the mark lasts about 6 s, the blast goes off right after it, and the ability ends about 0.8 s later.
- **Glowing:** each marked player glows from the mark until the blast, and Glowing is removed when the ability ends.
- **Blast position:** the centre is wherever the player is at the moment of detonation. The blast reaches 1 block below and 2.5 above that point.
- **Several blasts:** a player in the overlap of two blasts is hit by each.
- **Dropped marks:** a marked player who dies or goes creative or spectator is dropped from the mark with no blast.
- **Cooldown:** starts when the ability ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [doom_mark](doom_mark), [Factions](Factions)
