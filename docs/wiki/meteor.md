<!-- role: Ranged | summary: Rains fireballs or wither skulls from the sky onto the target's area. -->
The boss looks at its target and calls down fireballs or wither skulls that fall from high above the target's spot. Use it to push players out of a standing spot and punish those who stay still.

**How players beat it:** Keep moving. The meteors appear above where you stand after about 2 s and fall straight down. A ring of lava particles marks each real impact column, so step out of any ring.

| | |
|---|---|
| Hits | Whatever the projectiles hit, through vanilla explosions (players, mobs, blocks). Friendly-fire settings apply. |
| Damage | The vanilla fireball or wither skull. Not the ability damage multipliers. There is no damage setting. |
| Boss while casting | Keeps moving, but looks at the target |
| Starts when | Target within 40 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `count` | `3` | Meteors per cast. `0` or less drops none. |
| `height` | `20.0` | How far above the target's feet the meteors appear. |
| `type` | `"fireball"` | `"wither_skull"` drops wither skulls, with about 20% of them the blue, stronger kind. Any other value drops large fireballs. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "meteor", "cooldownTicks": 200, "params": { "count": 5, "height": 25.0, "type": "wither_skull", "taunt": "&4&lFrom above!" } }
```

## Details

- The windup is a fixed 20 steps, about 2 s. The meteors appear at the end of it, so the spot is chosen from where the target is at that moment, with no lead.
- With `count` above 1, each meteor lands at a random spot up to 3 blocks (in each direction) from the target. With `count` 1 it is exactly on the target.
- During the windup, smoke rings and flame particles show around the target, spread at random. They are only decoration. The lava ring drawn when the meteors appear is the one that marks the real columns.
- The explosion size is the vanilla large fireball (power 1). Fire and block damage follow the usual vanilla rules, including the `mobGriefing` game rule.
- `cooldownTicks` (default `60` when left out) starts when the cast ends. `200` is about 20 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [ranged_projectile](ranged_projectile), [shockwave](shockwave), [aoe_smash](aoe_smash)
