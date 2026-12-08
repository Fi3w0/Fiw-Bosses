<!-- role: Area | summary: Charges a growing ring, then slams the ground and launches everyone around the boss. -->
The boss stands still while a ring of smoke grows around it for about 2 s, then it slams the ground. Everyone in the circle takes damage and is thrown outward and up. Damage is lower toward the edge.

**How players beat it:** Run out of the circle during the 2 s windup, or be far enough from the boss that the edge hits weakly.

| | |
|---|---|
| Hits | Any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still (it can still turn) |
| Starts when | Target within `radius` + 2 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `5.0` | Size of the circle in blocks. The target must be within this plus 2 blocks to start. No clamp. |
| `damage` | `15.0` | Damage at the boss's feet. Falls off to 70% at the edge. Scaled by the phase and variant ability multipliers. |
| `knockback` | `2.0` | Sideways push strength, away from the boss. `0` removes the sideways push (the upward launch stays). |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks. Only after the smash hit something, and then 40% of the time. `&` colour codes work. |

## Example

```json
{ "type": "aoe_smash", "cooldownTicks": 100, "params": { "radius": 6.0, "damage": 18.0, "knockback": 2.5, "taunt": "&7&lFeel the ground shake." } }
```

## Details

- Windup is a fixed 20 steps, about 2 s. The slam lands at the end of it. The boss then stays put for 5 more steps, about 0.5 s.
- The distance is measured in 3D from the boss to each entity. Damage is `damage x (1 - 0.3 x distance / radius)`.
- Upward launch is 0.8 at the boss's feet, down to 0.4 at the edge.
- It can hit things on the way up too, but only entities whose position is within `radius`.
- `cooldownTicks` (default `60` when left out) starts when the move ends. `100` is about 10 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [shockwave](shockwave), [slam](slam), [melee_slash](melee_slash)
