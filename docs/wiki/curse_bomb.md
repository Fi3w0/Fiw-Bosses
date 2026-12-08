<!-- role: Marks | summary: Marks the nearest players with Glowing, then each mark explodes where the player is standing. -->
![role: Marks](https://img.shields.io/badge/role-Marks-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **marks the nearest players**. They glow and a ring of soul particles grows around their feet. When the timer ends, a blast goes off centred on each marked player, wherever they have moved to.

<!-- diagram: marks radius=24 count=2 label="bomb" -->
![Hit area](images/curse_bomb-area.svg)

> [!TIP]
> **How players beat it:** do not stand next to a marked player. Marked players should run away from the group, since the blast follows them and hurts everyone in its radius.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `targetRadius` | `24.0` | 16 to 32 | Players are chosen from a box this many blocks out from the boss in every direction (a cube, not a sphere). |
| `blastRadius` | `4.0` | 3 to 7 | Radius of each blast around its marked player, in blocks. Bigger forces the marked player to run farther from the group. |
| `damage` | `9.0` | 5 to 18 | Magic damage to each player in a blast. Ability multipliers apply. |
| `knockback` | `0.8` | 0.4 to 1.4 | Horizontal push away from the blast centre. A 0.35 upward push is always added. |
| `markTicks` | `60` | 40 to 100 | Time from the mark to the blast, about 6 s. This is the time players have to spread. |
| `maxTargets` | `2` | 1 to 4 | How many players are marked: the nearest ones. At least 1. |
| `hitMarkedPlayer` | `true` | | `false` makes a marked player immune to their own blast. Other marked players' blasts still hit them. |

This ability has no `taunt` setting.

## Examples

**Default.** Two marked players.

```json
{ "type": "curse_bomb", "cooldownTicks": 260 }
```

**Single mark** for an early phase: one player, long timer, safe for the marked player.

```json
{
  "type": "curse_bomb",
  "cooldownTicks": 320,
  "params": { "maxTargets": 1, "markTicks": 80, "blastRadius": 3, "hitMarkedPlayer": false }
}
```

**Chain reaction** for the last phase: many marks, big blasts, short timer.

```json
{
  "type": "curse_bomb",
  "cooldownTicks": 200,
  "params": { "maxTargets": 4, "markTicks": 45, "blastRadius": 6, "damage": 14, "knockback": 1.2 }
}
```

## Timeline

<!-- timeline: Mark 6 | Cleanup 0.8 | cooldown=26 -->
![Timeline](images/curse_bomb-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 260`. The blast goes off at the end of the mark, and the cooldown starts when the ability ends about 0.8 s later.

## Details

- **Who is hit:** survival and adventure players in each blast. Friendly-fire settings do not apply.
- **Starts when:** the boss has a living target and at least one survival or adventure player is within `targetRadius`. The boss keeps moving and fighting.
- **Glowing:** each marked player glows from the mark until the blast, and Glowing is removed when the ability ends.
- **Blast position:** the centre is wherever the player is at the moment of detonation. The blast reaches 1 block below and 2.5 above that point.
- **Several blasts:** a player in the overlap of two blasts is hit by each.
- **Dropped marks:** a marked player who dies or goes creative or spectator is dropped from the mark with no blast.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [doom_mark](doom_mark) · [Factions](Factions)
