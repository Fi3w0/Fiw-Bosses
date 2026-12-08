<!-- role: Defense | summary: When low on health, the boss channels for about 3 s and heals itself. -->
![role: Defense](https://img.shields.io/badge/role-Defense-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss glows with hearts and green sparkles for about 3 s and **regains health**. It only starts once the boss is at or below a health percentage you set. Use it as a comeback mechanic that players can beat by dealing enough damage during the channel.

<!-- diagram: self label="heal" -->
![Hit area](images/heal-area.svg)

> [!TIP]
> **How players beat it:** burst the boss down during the 3 s channel so the healing cannot catch up, or stagger your damage so it has to heal while you still outpace it.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `amount` | `30.0` | 20 to 100 | Total health restored over the channel, in health points (2 per heart). Health stops at the boss's maximum. Values below `0` are raised to `0`. |
| `belowPercent` | `0.3` | 0.2 to 0.5 | Health fraction at or below which it can start, `0` to `1`. `0.3` means 30%. `1` or more means it can start at any health. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the channel starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** Heals when below 30%.

```json
{"type": "heal", "cooldownTicks": 400, "params": {"taunt": "&aI will not fall!"}}
```

**Early phase:** a small heal that only triggers when low.

```json
{"type": "heal", "cooldownTicks": 600, "params": {"amount": 25.0, "belowPercent": 0.2}}
```

**Last phase:** a big heal that starts earlier.

```json
{
  "type": "heal",
  "cooldownTicks": 400,
  "params": {
    "amount": 80.0,
    "belowPercent": 0.4,
    "taunt": "&a&lThe light mends me!"
  }
}
```

## Timeline

<!-- timeline: Channel 3 | cooldown=40 -->
![Timeline](images/heal-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 400`. The first heal also waits for one full cooldown after the fight or phase starts.

## Details

- Hits nothing and does no damage, it only heals the boss. Starts when the boss is at or below `belowPercent` of its maximum health and the cooldown is over.
- The channel is fixed at 30 steps, about 3 s. `amount / 30` is restored every step.
- The first heal cannot happen until a full `cooldownTicks` has passed since the fight (or phase) started: `400` is about 40 s. After a heal, the same full cooldown counts again. A phase change rebuilds the abilities, so the timer starts over.
- The channel always completes, even if the boss goes back above `belowPercent` while healing.
- Healing counts as normal healing for other abilities that watch health (for example [dodge](dodge) ignores heals, and `cleanse` is separate).
- It holds no locks, so it runs alongside other abilities.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [shield](shield) · [Phases](Phases)
