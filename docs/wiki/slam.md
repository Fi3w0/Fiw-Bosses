<!-- role: Area | summary: A vortex gathers, the boss may shadow-step next to its target, then slams the ground. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss freezes while a dark vortex spirals inward. If the target is far away, the boss then **steps right next to it and slams the ground**, hitting everything around with damage and a strong launch. It is built as a heavy attack that is hard to outrun.

<!-- diagram: circle radius=5 label="slam" -->
![Hit area](images/slam-area.svg)

> [!TIP]
> **How players beat it:** watch the shrinking vortex. Because the boss can jump to you at the end of the windup, distance does not save you, so leave the circle where the slam will land, around your spot, after the step.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `5.0` | 4 to 8 | Size of the slam circle in blocks. No clamp. |
| `damage` | `20.0` | 10 to 30 | Damage at the boss's feet, falling to 60% at the edge. Scaled by the phase and variant ability multipliers. |
| `knockback` | `2.5` | 1.5 to 3.5 | Sideways push strength away from the boss. `0` removes the sideways push (the upward launch stays). |
| `windupTicks` | `16` | 10 to 30 | Charge time before the slam: `16`, about 1.6 s. Shorter is harder to react to. At least `1` (lower values are raised to 1). |
| `teleportRange` | `6.0` | 4 to 12 | If the target is farther than this when the windup ends, the boss steps next to it first. Set it very high to never step. `0` makes it step whenever the target is not on the boss. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{"type": "slam", "cooldownTicks": 80, "params": {"taunt": "&4&lNowhere to run."}}
```

**Early phase:** slow windup, never jumps to you.

```json
{
  "type": "slam",
  "cooldownTicks": 140,
  "params": {
    "damage": 12.0,
    "windupTicks": 24,
    "teleportRange": 100.0
  }
}
```

**Last phase:** fast, big and it always finds you.

```json
{
  "type": "slam",
  "cooldownTicks": 60,
  "params": {
    "radius": 6.5,
    "damage": 26.0,
    "knockback": 3.0,
    "windupTicks": 12,
    "teleportRange": 4.0
  }
}
```

## Timeline

<!-- timeline: Windup 1.6 | Aftershock 0.6 | cooldown=8 -->
![Timeline](images/slam-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 80`, counted after the aftershock ends.

## Details

- Hits any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). The boss stands still and keeps facing the target.
- Starts when the boss has a living target (no range limit).
- After the windup the slam lands, then the boss stays frozen for 6 more steps, about 0.6 s of aftershock rings.
- The shadow-step puts the boss 1.8 blocks in front of the target, on the near side, only if the boss fits there. If not, it slams where it stands.
- Damage is `damage x (1 - 0.4 x distance / radius)`, with distance measured in 3D from the boss. The upward launch is 1.1 at the centre, down to 0.5 at the edge.
- There is no random roll. It fires every time the cooldown is over.
- `cooldownTicks` (default `60` when left out) starts when the aftershock ends. `80` is about 8 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [aoe_smash](aoe_smash) · [shockwave](shockwave) · [teleport](teleport)
