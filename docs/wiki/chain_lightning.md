<!-- role: Ranged | summary: A bolt strikes the target, then jumps between nearby players. -->
An instant bolt of lightning leaps from the boss to a player, then on to other players nearby, damaging each one. It shows a jagged spark arc and a visual lightning strike at each victim (no fire, no mob changes). Use it against groups.

**How players beat it:** There is no windup. Stay out of the boss's radius, or spread out: the bolt can hit at most `bounces` players.

| | |
|---|---|
| Hits | Players only, within `radius` blocks of the boss |
| Damage | Lightning damage type |
| Boss while casting | Keeps moving (it only locks looking, and it is instant) |
| Starts when | The boss has a living target (any distance) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `bounces` | `3` | How many players are hit in total, including the first. `0` or less still hits one player. If fewer players are in range, fewer are hit. |
| `damage` | `8.0` | Damage to each player. Same for every jump. Scaled by the phase and variant ability multipliers. |
| `radius` | `12.0` | Only players within this many blocks of the boss can be hit, at every jump. No clamp. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks. Sent 40% of the time after the cast. `&` colour codes work. |

## Example

```json
{ "type": "chain_lightning", "cooldownTicks": 120, "params": { "bounces": 5, "damage": 10.0, "radius": 14.0, "taunt": "&e&lFeel the storm!" } }
```

## Details

- The first victim is the boss's current target if it is a player within `radius`, otherwise the nearest player. Each next victim is the nearest player to the last one that has not been hit yet.
- Jumps are not limited by distance between victims, only by the boss's `radius`.
- If no player is within `radius`, nothing happens, but the cooldown still starts.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `120` is about 12 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [beam](beam), [orbital](orbital), [lightning_radial](lightning_radial)
