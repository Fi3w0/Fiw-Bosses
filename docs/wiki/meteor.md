<!-- role: Ranged | summary: Rains fireballs or wither skulls from the sky onto the target's area. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: vanilla](https://img.shields.io/badge/damage-vanilla%20projectile-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss looks at its target and **calls down fireballs or wither skulls** that fall from high above the target's spot. Use it to push players out of a standing spot and punish those who stay still.

<!-- diagram: zone radius=3 label="meteors" -->
![Hit area](images/meteor-area.svg)

> [!TIP]
> **How players beat it:** keep moving. The meteors appear above where you stand after about 2 s and fall straight down. A ring of lava particles marks each real impact column, so step out of any ring.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `count` | `3` | 2 to 8 | Meteors per cast. At least `1` (lower values are raised to 1). |
| `height` | `20.0` | 15 to 30 | How far above the target's feet the meteors appear. Higher means a longer fall, so more time to see them coming. |
| `type` | `"fireball"` |  | `"wither_skull"` drops wither skulls, with about 20% of them the blue, stronger kind. Any other value drops large fireballs. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** Three fireballs.

```json
{"type": "meteor", "cooldownTicks": 200, "params": {"taunt": "&4&lFrom above!"}}
```

**Early phase:** a pair of fireballs, dropped from high up.

```json
{"type": "meteor", "cooldownTicks": 260, "params": {"count": 2, "height": 28.0}}
```

**Last phase:** a heavy rain of wither skulls.

```json
{
  "type": "meteor",
  "cooldownTicks": 160,
  "params": {
    "count": 7,
    "height": 25.0,
    "type": "wither_skull"
  }
}
```

## Timeline

<!-- timeline: Windup 2 | cooldown=20 -->
![Timeline](images/meteor-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 200`, counted when the cast ends.

## Details

- Hits whatever the projectiles hit, through vanilla explosions (players, mobs, blocks). Friendly-fire settings apply. Damage is the vanilla fireball or wither skull, not the ability damage multipliers. There is no damage setting.
- Starts when the target is within 40 blocks. The boss keeps moving, but looks at the target.
- The windup is a fixed 20 steps, about 2 s. The meteors appear at the end of it, so the spot is chosen from where the target is at that moment, with no lead.
- With `count` above 1, each meteor lands at a random spot up to 3 blocks (in each direction) from the target. With `count` 1 it is exactly on the target.
- During the windup, smoke rings and flame particles show around the target, spread at random. They are only decoration. The lava ring drawn when the meteors appear is the one that marks the real columns.
- The explosion size is the vanilla large fireball (power 1). Fire and block damage follow the usual vanilla rules, including the `mobGriefing` game rule.
- `cooldownTicks` (default `60` when left out) starts when the cast ends. `200` is about 20 s.

> [!WARNING]
> Wither skulls and fireballs can break blocks and start fires when `mobGriefing` is on. Test it in your arena first.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [ranged_projectile](ranged_projectile) · [shockwave](shockwave) · [aoe_smash](aoe_smash)
