<!-- role: Defense | summary: One-shot auto-revive: the next killing blow is cancelled and the boss comes back at part health. -->
![role: Defense](https://img.shields.io/badge/role-Defense-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

While armed, the boss **survives the next hit that would have left it at 1 health or less**. The hit is cancelled, the boss jumps back to a fraction of its max health, and it gets a short burst of Regeneration and Resistance with a totem effect. After that it needs a while to arm again.

<!-- diagram: self label="revive" -->
![Hit area](images/second_wind-area.svg)

> [!TIP]
> **How players beat it:** expect the boss to come back once. Save damage cooldowns and keep pressure on after the revive, while Resistance lasts only about 3 s.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `revivePercent` | `0.5` | 0.25 to 0.6 | Health fraction the boss comes back at. Higher means a longer second half of the fight. Limited to `0.05` to `1.0`. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the boss arms the revive (not when it is used). `&` colour codes work. |

The re-arm delay is the ability's `cooldownTicks`, see Details.

## Examples

**Default, with a taunt.** Sets a long re-arm delay so it triggers about once a fight.

```json
{ "type": "second_wind", "cooldownTicks": 6000, "params": { "taunt": "&c...not yet." } }
```

**Gentle revive** for an easy boss: comes back weak.

```json
{ "type": "second_wind", "cooldownTicks": 6000, "params": { "revivePercent": 0.25 } }
```

**Stubborn** for a hard boss: comes back strong.

```json
{ "type": "second_wind", "cooldownTicks": 4000, "params": { "revivePercent": 0.6 } }
```

## Details

- **Who it affects:** only the boss itself. It is not a cast: it only arms the revive and locks nothing.
- **Starts when:** the boss is not already armed and the re-arm delay is over. At the start of the fight the delay is already over, so it arms at once. No target needed.
- **The trigger:** a hit that would take the boss to 1 health or less, after shields, damage protection, adaptation and damage reduction have been applied. The hit does no damage at all.
- **After the revive:** Regeneration II for 5 s and Resistance II for 3 s, both in real ticks.
- **Re-arm delay:** `cooldownTicks` is the wait after the revive is spent. It counts about 2 game ticks per unit, so `6000` is about 10 minutes. Short values make the boss nearly unkillable. If you leave it out, the default is `60`, about 6 s, which is almost never what you want.
- **Armed state:** it stays armed until used, even across phase changes.
- **Admin kills:** `/kill` and `/boss kill` ignore it.

> [!WARNING]
> Always set `cooldownTicks` yourself. The default of `60` re-arms the revive in about 6 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [Damage Protection](Damage-Protection)
