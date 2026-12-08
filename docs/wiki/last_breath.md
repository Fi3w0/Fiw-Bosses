<!-- role: Area | summary: A low-health channel that ends in a huge wither blast unless players hurt the boss enough to interrupt it. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

When the boss is badly hurt it **stops and channels** for several seconds while a ring of soul particles grows to the full blast radius. If the channel finishes, a huge blast hits everything in range with heavy magic damage, knockback and Wither. If players deal enough damage during the channel, it is cancelled.

<!-- diagram: circle radius=18 label="blast" -->
![Hit area](images/last_breath-area.svg)

> [!TIP]
> **How players beat it:** burst the boss down during the channel. Losing `interruptDamage` health since the cast began cancels it with no blast. Otherwise get out of the radius before the channel ends.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `belowPercent` | `0.25` | 0.15 to 0.4 | Health fraction at or below which it can start. `0.25` is 25%. `1.0` or more means always. |
| `channelTicks` | `80` | 50 to 120 | Channel time before the blast, about 8 s. Longer gives players more time to interrupt or run. `0` blasts on the first step. |
| `radius` | `18.0` | 12 to 26 | Blast radius in blocks (a sphere around the boss). |
| `damage` | `24.0` | 12 to 40 | Magic damage to each victim. Ability multipliers apply. `0` or less means no damage. |
| `knockback` | `2.2` | 1 to 3 | Horizontal push away from the boss. A 0.45 upward push is always added. |
| `interruptDamage` | `14.0` | 8 to 40 | Health the boss must lose during the channel to cancel it. Raising it makes the interrupt harder. `0` or less means it cannot be interrupted. |
| `witherDuration` | `120` | 60 to 200 | Wither II time in game ticks, so `120` is 6 s. `0` or less means no Wither. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the channel starts. `&` colour codes work. |

## Examples

**Default, with a taunt.**

```json
{ "type": "last_breath", "cooldownTicks": 600, "params": { "taunt": "&4Witness my last breath!" } }
```

**Easy to stop** for a first fight at low health: long channel, small interrupt.

```json
{
  "type": "last_breath",
  "cooldownTicks": 800,
  "params": { "belowPercent": 0.2, "channelTicks": 100, "interruptDamage": 9, "damage": 16 }
}
```

**Final stand** for an enrage: short, huge and hard to interrupt.

```json
{
  "type": "last_breath",
  "cooldownTicks": 500,
  "params": {
    "belowPercent": 0.35, "channelTicks": 60, "radius": 24, "damage": 34,
    "interruptDamage": 30, "witherDuration": 180
  }
}
```

## Timeline

<!-- timeline: Channel 8 | Blast 1 | cooldown=60 -->
![Timeline](images/last_breath-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 600`. It starts when the ability ends, including when it was interrupted.

## Details

- **Who is hit:** any mob the boss may hit, including creative players (they take no damage). Friendly-fire settings apply.
- **Starts when:** the boss is at or below `belowPercent` health and the target is within `radius` + 8 blocks. The boss stands still and turns to face the target.
- **Timing at the defaults:** the channel is about 8 s, the blast comes right after, and the ability ends about 1 s later.
- **Interrupt rule:** each step the game compares the boss's health now with its health when the cast started. Any source counts, not only players, and healing offsets the loss. When the loss reaches `interruptDamage` the channel stops with a smoke puff. The cooldown still starts.
- **Reaching it again:** because `belowPercent` is a health fraction, the boss will try again after the cooldown for as long as it stays low.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [fear_burst](fear_burst)
