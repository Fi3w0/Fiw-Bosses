<!-- role: Area | summary: Charges a growing ring, then slams the ground and launches everyone around the boss. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss stands still while a ring of smoke grows around it for about 2 s, then it **slams the ground**. Everyone in the circle takes damage and is thrown outward and up. Damage is lower toward the edge.

<!-- diagram: circle radius=5 label="smash" -->
![Hit area](images/aoe_smash-area.svg)

> [!TIP]
> **How players beat it:** run out of the circle during the 2 s windup, or be far enough from the boss that the edge hits weakly.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `5.0` | 4 to 9 | Size of the circle in blocks. The target must be within this plus 2 blocks to start. Bigger is harder to leave in 2 s. No clamp. |
| `damage` | `15.0` | 8 to 24 | Damage at the boss's feet. Falls off to 70% at the edge. Scaled by the phase and variant ability multipliers. |
| `knockback` | `2.0` | 1 to 3 | Sideways push strength, away from the boss. `0` removes the sideways push (the upward launch stays). |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks. Only after the smash hit something, and then 40% of the time. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{
  "type": "aoe_smash",
  "cooldownTicks": 100,
  "params": {
    "taunt": "&7&lFeel the ground shake."
  }
}
```

**Early phase:** small and weak.

```json
{
  "type": "aoe_smash",
  "cooldownTicks": 140,
  "params": {
    "radius": 4.0,
    "damage": 9.0,
    "knockback": 1.2
  }
}
```

**Last phase:** huge and heavy.

```json
{
  "type": "aoe_smash",
  "cooldownTicks": 70,
  "params": {
    "radius": 8.0,
    "damage": 22.0,
    "knockback": 2.8
  }
}
```

## Timeline

<!-- timeline: Windup 2 | Aftermath 0.5 | cooldown=10 -->
![Timeline](images/aoe_smash-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 100`, counted after the move ends.

## Details

- Hits any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). Starts when the target is within `radius` + 2 blocks. The boss stands still (it can still turn).
- Windup is a fixed 20 steps, about 2 s. The slam lands at the end of it. The boss then stays put for 5 more steps, about 0.5 s.
- The distance is measured in 3D from the boss to each entity. Damage is `damage x (1 - 0.3 x distance / radius)`.
- Upward launch is 0.8 at the boss's feet, down to 0.4 at the edge.
- It can hit things on the way up too, but only entities whose position is within `radius`.
- `cooldownTicks` (default `60` when left out) starts when the move ends. `100` is about 10 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [shockwave](shockwave) · [slam](slam) · [melee_slash](melee_slash)
