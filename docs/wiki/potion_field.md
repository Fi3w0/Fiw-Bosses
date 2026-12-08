<!-- role: Area | summary: Lobs a potion that lands as a lingering field applying a status effect to players inside. -->
The boss winds up and lobs a purple potion at its target. Where it lands, a field of the chosen radius stays on the ground for many seconds. Players standing in it keep getting the chosen effect (Slowness by default). It can also deal a single hit of damage on landing.

**How players beat it:** Move out of the circle and stay out. The potion does not hit players directly, only the ground, so a thrown potion that misses you still leaves the field. The effect fades a few seconds after you leave.

| | |
|---|---|
| Hits | Players only, not creative or spectator, inside the field |
| Damage | Magic, ignores armor, only if `damage` is above 0 and only on landing. The effect itself works as normal. |
| Boss while casting | Keeps moving and fighting, and looks at the target during the windup |
| Starts when | The boss has a living target (no distance limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `effect` | `minecraft:slowness` | Effect id to apply, for example `minecraft:poison`, `minecraft:weakness`, `minecraft:wither`. An unknown or misspelt id falls back to Slowness with no warning. |
| `amplifier` | `1` | Effect level minus one: `0` is level I, `1` is level II. Keep it at `0` or above. |
| `effectDuration` | `100` | Length of each application, in real ticks. `100` is 5 s. |
| `applyInterval` | `20` | Steps between applications while the field lasts. `20` is about 2 s. `0` or less applies it every step. |
| `fieldDuration` | `200` | How long the field lasts after landing, in steps. `200` is about 20 s. |
| `fieldRadius` | `5.0` | Radius of the field in blocks, measured as a sphere, and from 1 block below to 3 above the landing point. |
| `damage` | `0.0` | One hit of damage to players already inside the field when the potion lands. `0` or less is none. Multiplied by the boss's ability damage scale. |
| `throwSpeed` | `0.6` | Starting speed of the potion in blocks per step. Higher is a flatter, longer throw. |

## Example

```json
{ "type": "potion_field", "cooldownTicks": 120, "params": { "effect": "minecraft:poison", "amplifier": 0, "effectDuration": 80, "applyInterval": 20, "fieldDuration": 200, "fieldRadius": 6, "damage": 3 } }
```

## Details

- The windup is a fixed 20 steps (about 2 s). The potion is aimed at the target's lower body at that moment.
- The potion is not a real item. It is a particle that flies in an arc (it loses 0.04 of vertical speed per step) until it is over a solid block. It does not hit players on the way.
- Effects are applied for the first time `applyInterval` steps after landing, then repeated. Because `effectDuration` is counted in real ticks and `applyInterval` in steps (2 ticks each), the effect covers the gap only if `effectDuration` is at least twice `applyInterval`. The defaults (100 against 40) leave no gaps.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the field vanishes.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [ranged_projectile](ranged_projectile), [gravity_well](gravity_well)
