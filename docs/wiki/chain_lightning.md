<!-- role: Ranged | summary: A bolt strikes the target, then jumps between nearby players. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

An instant bolt of lightning **leaps from the boss to a player, then on to other players nearby**, damaging each one. It shows a jagged spark arc and a visual lightning strike at each victim (no fire, no mob changes). Use it against groups.

<!-- diagram: tether radius=12 count=3 label="bolt" -->
![Hit area](images/chain_lightning-area.svg)

> [!TIP]
> **How players beat it:** there is no windup. Stay out of the boss's radius, or spread out: the bolt can hit at most `bounces` players.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `bounces` | `3` | 2 to 6 | How many players are hit in total, including the first. `0` or less still hits one player. If fewer players are in range, fewer are hit. |
| `damage` | `8.0` | 4 to 14 | Damage to each player. Same for every jump. Scaled by the phase and variant ability multipliers. |
| `radius` | `12.0` | 8 to 20 | Only players within this many blocks of the boss can be hit, at every jump. No clamp. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks. Sent 40% of the time after the cast. `&` colour codes work. |

## Examples

**Default, with a taunt.** Hits up to three players.

```json
{
  "type": "chain_lightning",
  "cooldownTicks": 120,
  "params": {
    "taunt": "&e&lFeel the storm!"
  }
}
```

**Early phase:** a short, weak bolt.

```json
{
  "type": "chain_lightning",
  "cooldownTicks": 200,
  "params": {
    "bounces": 2,
    "damage": 5.0,
    "radius": 10.0
  }
}
```

**Last phase:** a wide bolt that jumps a lot.

```json
{
  "type": "chain_lightning",
  "cooldownTicks": 100,
  "params": {
    "bounces": 6,
    "damage": 11.0,
    "radius": 18.0
  }
}
```

## Details

- Hits players only, within `radius` blocks of the boss. Damage uses the lightning damage type. Starts when the boss has a living target (any distance).
- The boss keeps moving (it only locks looking, and it is instant).
- The first victim is the boss's current target if it is a player within `radius`, otherwise the nearest player. Each next victim is the nearest player to the last one that has not been hit yet.
- Jumps are not limited by distance between victims, only by the boss's `radius`.
- If no player is within `radius`, nothing happens, but the cooldown still starts.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `120` is about 12 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [beam](beam) · [orbital](orbital) · [lightning_radial](lightning_radial)
