<!-- role: Control | summary: A portal vortex drags every nearby player toward the boss for about 2 s. -->
![role: Control](https://img.shields.io/badge/role-Control-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

Portal particles spiral inward and **every player in range is dragged toward the boss**, harder the farther out they are. It does no damage. Use it to force players into melee range or into another ability's area.

<!-- diagram: circle radius=10 label="pull" -->
![Hit area](images/pull-area.svg)

> [!TIP]
> **How players beat it:** break line by moving or jumping away with speed, or use the pull deliberately to close in. Move toward the edge of the pull's radius early. The pull is strongest at the edge.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `10.0` | 6 to 16 | Size of the pull sphere in blocks. A bigger sphere catches players who thought they were safe at range. No clamp. |
| `strength` | `0.8` | 0.4 to 1.5 | Pull force at the very edge of the radius, applied every step. Closer players are pulled with `strength x distance / radius`, so half as hard at half the radius. A negative value pushes players away. |
| `duration` | `20` | 10 to 40 | How long it lasts: `20`, about 2 s. `0` or less makes it end at once. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when it starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** Drags players in for 2 s.

```json
{"type": "pull", "cooldownTicks": 160, "params": {"taunt": "&5&lCome here!"}}
```

**Early phase:** short and gentle, easy to resist.

```json
{
  "type": "pull",
  "cooldownTicks": 200,
  "params": {
    "radius": 8.0,
    "strength": 0.5,
    "duration": 15
  }
}
```

**Last phase:** wide and strong, a setup for an area attack.

```json
{
  "type": "pull",
  "cooldownTicks": 140,
  "params": {
    "radius": 14.0,
    "strength": 1.4,
    "duration": 30
  }
}
```

## Timeline

<!-- timeline: Vortex 2 | cooldown=16 -->
![Timeline](images/pull-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 160`, counted after the vortex ends.

## Details

- Hits players only (including creative mode), inside a sphere of `radius` blocks around the boss's feet. Does no damage. Starts when the boss has a living target (any distance).
- Players closer than 1.5 blocks to the boss are not pulled any more, so they do not get stuck inside it.
- The pull has a small upward part (30% of the vertical direction to the boss's chest).
- At the end, an implosion burst of portal particles and an Enderman sound play.
- Other mobs are not pulled.
- `cooldownTicks` (default `60` when left out) starts when the vortex ends. `160` is about 16 s.
- It holds no locks, so it runs alongside other abilities, which is what makes it a good setup for [aoe_smash](aoe_smash) or [melee_slash](melee_slash).

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [swap](swap) · [aoe_smash](aoe_smash) · [shockwave](shockwave)
