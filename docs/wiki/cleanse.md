<!-- role: Defense | summary: Strips every harmful effect off the boss and blocks new ones for a few seconds. -->
![role: Defense](https://img.shields.io/badge/role-Defense-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **removes every bad status effect from itself**, then ignores any new ones for a short time. Use it against fights where players lean on poison, Slowness, Weakness or similar potions.

<!-- diagram: self label="cleanse" -->
![Hit area](images/cleanse-area.svg)

> [!TIP]
> **How players beat it:** do not rely on one long debuff. Time your effects for when the immunity has ended, or when the cleanse is on cooldown.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `resistTicks` | `60` | 20 to 120 | How long the boss ignores new harmful effects after a cleanse, in real game ticks. `60` is 3 s. Longer makes debuff builds useless for longer. `0` or less means no immunity window. |
| `requireDebuff` | `true` | | `true`: only cleanse when the boss has an effect to remove, so the cooldown is not wasted. `false`: cleanse every time the cooldown ends. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the boss cleanses. `&` colour codes work. |

## Examples

**Default, with a taunt.**

```json
{ "type": "cleanse", "cooldownTicks": 200, "params": { "taunt": "&fYour poisons mean nothing." } }
```

**Slow to react** for an early phase: long cooldown and a short immunity.

```json
{ "type": "cleanse", "cooldownTicks": 400, "params": { "resistTicks": 30 } }
```

**Untouchable** for the last phase: quick cooldown and a long immunity.

```json
{ "type": "cleanse", "cooldownTicks": 120, "params": { "resistTicks": 100 } }
```

## Details

- **Who it affects:** only the boss itself. It is not a cast: it is instant and locks nothing.
- **Starts when:** off cooldown and (with the default `requireDebuff`) the boss has at least one harmful effect. It does not need a target.
- **What counts as harmful:** every effect that is not beneficial. Neutral effects such as Glowing are removed too, and blocked while the immunity lasts. Beneficial effects (Regeneration, Resistance, Invisibility from [mirror_image](mirror_image)) are kept.
- **With `requireDebuff` true** the cleanse fires the moment a harmful effect lands, as soon as its cooldown is over.
- **Cooldown:** `cooldownTicks` counts about 2 game ticks per unit, so `200` is about 20 s. It starts at each cleanse. `resistTicks` is real ticks and does not follow that rule.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [adaptation](adaptation)
