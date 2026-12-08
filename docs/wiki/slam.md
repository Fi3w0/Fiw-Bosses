<!-- role: Area | summary: A vortex gathers, the boss may shadow-step next to its target, then slams the ground. -->
The boss freezes while a dark vortex spirals inward. If the target is far away, the boss then steps right next to it and slams the ground, hitting everything around with damage and a strong launch. It is built as a heavy attack that is hard to outrun.

**How players beat it:** Watch the shrinking vortex. Because the boss can jump to you at the end of the windup, distance does not save you, so leave the circle where the slam will land, around your spot, after the step.

| | |
|---|---|
| Hits | Any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still and keeps facing the target |
| Starts when | The boss has a living target (no range limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `5.0` | Size of the slam circle in blocks. No clamp. |
| `damage` | `20.0` | Damage at the boss's feet, falling to 60% at the edge. Scaled by the phase and variant ability multipliers. |
| `knockback` | `2.5` | Sideways push strength away from the boss. `0` removes the sideways push (the upward launch stays). |
| `windupTicks` | `16` | Charge time before the slam: `16`, about 1.6 s. At least `1` (lower values are raised to 1). |
| `teleportRange` | `6.0` | If the target is farther than this when the windup ends, the boss steps next to it first. Set it very high to never step. `0` makes it step whenever the target is not on the boss. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "slam", "cooldownTicks": 80, "params": { "radius": 5.0, "damage": 18.0, "knockback": 2.8, "windupTicks": 12, "teleportRange": 5.0, "taunt": "&4&lNowhere to run." } }
```

## Details

- After the windup the slam lands, then the boss stays frozen for 6 more steps, about 0.6 s of aftershock rings.
- The shadow-step puts the boss 1.8 blocks in front of the target, on the near side, only if the boss fits there. If not, it slams where it stands.
- Damage is `damage x (1 - 0.4 x distance / radius)`, with distance measured in 3D from the boss. The upward launch is 1.1 at the centre, down to 0.5 at the edge.
- There is no random roll. It fires every time the cooldown is over.
- `cooldownTicks` (default `60` when left out) starts when the aftershock ends. `80` is about 8 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [aoe_smash](aoe_smash), [shockwave](shockwave), [teleport](teleport)
