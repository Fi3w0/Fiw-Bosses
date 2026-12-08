<!-- role: Control | summary: Lifts nearby players with Levitation and pulls them in, then drops them. -->
A funnel of portal particles forms around the boss. Players inside it float upward with Levitation and are dragged toward the boss. When it ends, the Levitation runs out and they fall, taking fall damage and optional impact damage.

**How players beat it:** Stay outside the radius, or fight your way out of the pull. Bring Slow Falling or water for the drop.

| | |
|---|---|
| Hits | Survival and adventure players within `radius` of the boss. Friendly-fire settings do not apply. |
| Damage | Magic, ignores armor (only the optional `impactDamage`). The fall is normal fall damage. |
| Boss while casting | Keeps moving and fighting. The well moves with it. |
| Starts when | Target within `radius` + 6 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `8.0` | Well radius in blocks (a sphere around the boss). The cast starts when the target is within this plus 6. |
| `pullStrength` | `0.5` | Horizontal pull toward the boss. Each step adds `pullStrength x 0.15` to the player's speed. `0` = no pull. |
| `levitationAmplifier` | `2` | Levitation level minus 1. `2` is Levitation III. Higher lifts faster and higher. |
| `duration` | `50` | How long the well lasts, about 5 s. `0` or less ends it after one step. |
| `impactDamage` | `0.0` | Magic damage when the well ends. `0` or less = none. Ability multipliers apply. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "gravity_well", "cooldownTicks": 260, "params": { "radius": 9, "duration": 60, "levitationAmplifier": 2, "impactDamage": 6 } }
```

## Details

- **Timing at the defaults:** the well lasts about 5 s. Players keep rising for the whole time, then fall about half a second after it ends.
- **Pull:** players already within 1 block of the boss horizontally are not pulled. The pull is gentle at the default strength.
- **Levitation:** it is re-applied every step with a 12 tick (0.6 s) length so it ends right after the well does.
- **Impact:** `impactDamage` hits players within `radius` of the boss when the well ends, even if the ability was cut short by a phase change.
- **Cooldown:** starts when the well ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases)
