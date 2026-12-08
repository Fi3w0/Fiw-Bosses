<!-- role: Area | summary: Lobs a potion that lands as a lingering field applying a status effect to players inside. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss winds up and **lobs a purple potion** at its target. Where it lands, a field of the chosen radius stays on the ground for many seconds. Players standing in it keep getting the chosen effect (Slowness by default). It can also deal a single hit of damage on landing.

<!-- diagram: zone radius=5 label="potion field" -->
![Hit area](images/potion_field-area.svg)

> [!TIP]
> **How players beat it:** move out of the circle and stay out. The potion does not hit players directly, only the ground, so a thrown potion that misses you still leaves the field. The effect fades a few seconds after you leave.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `effect` | `minecraft:slowness` | | Effect id to apply, for example `minecraft:poison`, `minecraft:weakness`, `minecraft:wither`. An unknown or misspelt id falls back to Slowness with no warning. |
| `amplifier` | `1` | 0 to 2 | Effect level minus one: `0` is level I, `1` is level II. Keep it at `0` or above. High levels of poison or wither are very harsh. |
| `effectDuration` | `100` | 60 to 160 | Length of each application, in real ticks. `100` is 5 s. At least `1`, lower values are raised to `1`. |
| `applyInterval` | `20` | 10 to 40 | Steps between applications while the field lasts. `20` is about 2 s. `0` or less applies it every step. |
| `fieldDuration` | `200` | 100 to 300 | How long the field lasts after landing, in steps. `200` is about 20 s. A long field takes space away for a long time. |
| `fieldRadius` | `5.0` | 3 to 8 | Radius of the field in blocks, measured as a sphere, and from 1 block below to 3 above the landing point. |
| `damage` | `0.0` | 0 to 6 | One hit of damage to players already inside the field when the potion lands. It ignores armor. `0` or less is none. Multiplied by the boss's ability damage scale. |
| `throwSpeed` | `0.6` | 0.4 to 1 | Starting speed of the potion in blocks per step. Higher is a flatter, longer throw. |

## Examples

**Default.** A slowness field with no damage. This ability has no `taunt` setting.

```json
{ "type": "potion_field", "cooldownTicks": 120 }
```

**Weak mist** for an early phase: small, short, mild effect.

```json
{
  "type": "potion_field",
  "cooldownTicks": 200,
  "params": { "amplifier": 0, "fieldRadius": 3.5, "fieldDuration": 120 }
}
```

**Plague pool** for the last phase: a large poison field with a hit on landing.

```json
{
  "type": "potion_field",
  "cooldownTicks": 100,
  "params": {
    "effect": "minecraft:poison", "amplifier": 0, "effectDuration": 80,
    "applyInterval": 20, "fieldDuration": 240, "fieldRadius": 7, "damage": 4
  }
}
```

## Timeline

<!-- timeline: Windup 2 | Field 20 | cooldown=12 -->
![Timeline](images/potion_field-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 120`. It counts every 2nd tick, so `120` is about 12 s, and it starts after the field vanishes. The field begins when the potion lands, a moment after the windup.

## Details

- Hits players only, not creative or spectator, inside the field. The damage is magic and only on landing, and only if `damage` is above 0. The effect itself works as normal.
- Starts when the boss has a living target (no distance limit). The boss keeps moving and fighting, and looks at the target during the windup.
- The windup is a fixed 20 steps (about 2 s). The potion is aimed at the target's lower body at that moment.
- The potion is not a real item. It is a particle that flies in an arc (it loses 0.04 of vertical speed per step) until it is over a solid block. It does not hit players on the way.
- Effects are applied for the first time `applyInterval` steps after landing, then repeated. Because `effectDuration` is counted in real ticks and `applyInterval` in steps (2 ticks each), the effect covers the gap only if `effectDuration` is at least twice `applyInterval`. The defaults (100 against 40) leave no gaps.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the field vanishes.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [ranged_projectile](ranged_projectile) · [gravity_well](gravity_well)
