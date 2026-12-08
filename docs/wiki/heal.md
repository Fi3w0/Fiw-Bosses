<!-- role: Defense | summary: When low on health, the boss channels for about 3 s and heals itself. -->
The boss glows with hearts and green sparkles for about 3 s and regains health. It only starts once the boss is at or below a health percentage you set. Use it as a comeback mechanic that players can interrupt by dealing enough damage during the channel.

**How players beat it:** Burst the boss down during the 3 s channel so the healing cannot catch up, or stagger your damage so it has to heal while you still outpace it.

| | |
|---|---|
| Hits | Nothing, it only heals the boss |
| Damage | None |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss is at or below `belowPercent` of its maximum health and the cooldown is over |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `amount` | `30.0` | Total health restored over the channel, in health points (2 per heart). Health stops at the boss's maximum. A negative value would hurt the boss, so keep it at `0` or above. |
| `belowPercent` | `0.3` | Health fraction at or below which it can start, `0` to `1`. `0.3` means 30%. `1` or more means it can start at any health. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the channel starts. `&` colour codes work. |

## Example

```json
{ "type": "heal", "cooldownTicks": 400, "params": { "amount": 60.0, "belowPercent": 0.25, "taunt": "&aI will not fall!" } }
```

## Details

- The channel is fixed at 30 steps, about 3 s. `amount / 30` is restored every step.
- The first heal cannot happen until a full `cooldownTicks` has passed since the fight (or phase) started: `400` is about 40 s. After a heal, the same full cooldown counts again. A phase change rebuilds the abilities, so the timer starts over.
- The channel always completes, even if the boss goes back above `belowPercent` while healing.
- Healing counts as normal healing for other abilities that watch health (for example [dodge](dodge) ignores heals, and `cleanse` is separate).
- It holds no locks, so it runs alongside other abilities.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [shield](shield), [Phases](Phases)
