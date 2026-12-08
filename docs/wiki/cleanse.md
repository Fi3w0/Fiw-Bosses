<!-- role: Defense | summary: Strips every harmful effect off the boss and blocks new ones for a few seconds. -->
The boss removes every bad status effect from itself, then ignores any new ones for a short time. Use it against fights where players lean on poison, Slowness, Weakness or similar potions.

**How players beat it:** Do not rely on one long debuff. Time your effects for when the immunity has ended, or when the cleanse is on cooldown.

| | |
|---|---|
| Hits | Only the boss itself. |
| Damage | None |
| Boss while casting | Not a cast. It is instant and locks nothing. |
| Starts when | Off cooldown and (with the default `requireDebuff`) the boss has at least one harmful effect. It does not need a target. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `resistTicks` | `60` | How long the boss ignores new harmful effects after a cleanse, in game ticks. `60` is 3 s. `0` or less = no immunity window. |
| `requireDebuff` | `true` | `true`: only cleanse when the boss has an effect to remove, so the cooldown is not wasted. `false`: cleanse every time the cooldown ends. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the boss cleanses. `&` colour codes work. |

## Example

```json
{ "type": "cleanse", "cooldownTicks": 200, "params": { "resistTicks": 80, "taunt": "&fYour poisons mean nothing." } }
```

## Details

- **What counts as harmful:** every effect that is not beneficial. Neutral effects such as Glowing are removed too, and blocked while the immunity lasts. Beneficial effects (Regeneration, Resistance, Invisibility from [mirror_image](mirror_image)) are kept.
- **With `requireDebuff` true** the cleanse fires the moment a harmful effect lands, as soon as its cooldown is over.
- **Cooldown:** `cooldownTicks` counts about 2 game ticks per unit, so `200` is about 20 s. It starts at each cleanse. `resistTicks` is real ticks and does not follow that rule.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases)
