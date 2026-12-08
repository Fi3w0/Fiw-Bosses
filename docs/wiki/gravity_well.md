<!-- role: Control | summary: Lifts nearby players with Levitation and pulls them in, then drops them. -->
![role: Control](https://img.shields.io/badge/role-Control-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

A funnel of portal particles forms around the boss. Players inside it **float upward with Levitation and are dragged toward the boss**. When it ends, the Levitation runs out and they fall, taking fall damage and optional impact damage.

<!-- diagram: circle radius=8 label="well" -->
![Hit area](images/gravity_well-area.svg)

> [!TIP]
> **How players beat it:** stay outside the radius, or fight your way out of the pull. Bring Slow Falling or water for the drop.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `8.0` | 5 to 14 | Well radius in blocks (a sphere around the boss). The cast starts when the target is within this plus 6. |
| `pullStrength` | `0.5` | 0.2 to 1.5 | Horizontal pull toward the boss. Each step adds `pullStrength x 0.15` to the player's speed. `0` means no pull. |
| `levitationAmplifier` | `2` | 1 to 4 | Levitation level minus 1. `2` is Levitation III. Higher lifts faster and higher, so the fall hurts more. |
| `duration` | `50` | 30 to 80 | How long the well lasts, about 5 s. Longer means a higher lift and a bigger fall. `0` or less ends it after one step. |
| `impactDamage` | `0.0` | 0 to 10 | Magic damage when the well ends. `0` or less means none. Ability multipliers apply. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** Fall damage only.

```json
{ "type": "gravity_well", "cooldownTicks": 260, "params": { "taunt": "&dGravity bends to me." } }
```

**Light lift** for an early phase: short and gentle.

```json
{
  "type": "gravity_well",
  "cooldownTicks": 320,
  "params": { "radius": 6, "duration": 35, "levitationAmplifier": 1, "pullStrength": 0.3 }
}
```

**Crushing well** for the last phase: wide, strong pull, with impact damage.

```json
{
  "type": "gravity_well",
  "cooldownTicks": 200,
  "params": { "radius": 11, "duration": 70, "levitationAmplifier": 3, "pullStrength": 1.0, "impactDamage": 8 }
}
```

## Timeline

<!-- timeline: Well 5 | cooldown=26 -->
![Timeline](images/gravity_well-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 260`. It starts when the well ends. Players fall about half a second after it ends.

## Details

- **Who is hit:** survival and adventure players within `radius` of the boss. Friendly-fire settings do not apply. The fall is normal fall damage.
- **Starts when:** the target is within `radius` + 6 blocks. The boss keeps moving and fighting, and the well moves with it.
- **Pull:** players already within 1 block of the boss horizontally are not pulled. The pull is gentle at the default strength.
- **Levitation:** it is re-applied every step with a 12 tick (0.6 s) length so it ends right after the well does.
- **Impact:** `impactDamage` hits players within `radius` of the boss when the well ends, even if the ability was cut short by a phase change.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [soul_tether](soul_tether)
