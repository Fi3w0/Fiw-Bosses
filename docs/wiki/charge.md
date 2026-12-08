<!-- role: Mobility | summary: Roars, locks onto a spot, then rams straight through everything in the way. -->
![role: Mobility](https://img.shields.io/badge/role-Mobility-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss stops and roars for about 1 s, then **dashes in a straight line** toward where the target was and damages and launches everything it touches. Use it to punish players who stand at medium distance.

<!-- diagram: line length=10 width=3 label="charge" -->
![Hit area](images/charge-area.svg)

> [!TIP]
> **How players beat it:** sidestep during the 1 s roar. The dash line is fixed when the roar starts, so moving out of the line makes the boss miss.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `speed` | `1.5` | 1.0 to 2.5 | Dash speed. Each step the boss is pushed at `speed x 0.5` blocks, and the dash is timed from it. Higher means a faster, shorter dash in time. At least `0.1` (lower values are raised to it). |
| `damage` | `15.0` | 8 to 24 | Damage to each entity hit, once per charge. Scaled by the phase and variant ability multipliers. |
| `distance` | `10.0` | 6 to 16 | About how far the dash goes. Also sets the start range: the target must be 5 to `distance` + 5 blocks away. Values under 0 mean it never starts. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the roar starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{"type": "charge", "cooldownTicks": 120, "params": {"taunt": "&cRun!"}}
```

**Early phase:** slow, short and weak, easy to sidestep.

```json
{
  "type": "charge",
  "cooldownTicks": 160,
  "params": {
    "speed": 1.2,
    "damage": 9.0,
    "distance": 8.0
  }
}
```

**Last phase:** fast, far and heavy.

```json
{
  "type": "charge",
  "cooldownTicks": 80,
  "params": {
    "speed": 2.2,
    "damage": 20.0,
    "distance": 14.0
  }
}
```

## Timeline

<!-- timeline: Roar 1 | Dash 1.3 | cooldown=12 -->
![Timeline](images/charge-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 120`, counted after the dash ends.

## Details

- Hits any living entity the boss may hit that it touches (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). Starts when the target is between 5 and `distance` + 5 blocks away.
- Windup is a fixed 10 steps, about 1 s, where the boss is held in place. Then the dash lasts `distance / (speed x 0.5)` steps, limited to 5 to 30 steps (0.5 to 3 s). With the defaults that is 13 steps, about 1.3 s. During the dash the boss cannot steer or look elsewhere.
- The direction is set at the start of the windup and never changes, even if the target moves. It aims in the horizontal plane of the target's position, not around obstacles.
- The hit box is the boss's own box plus 0.8 blocks on every side. Each entity is hit once per charge.
- Knockback is fixed: 1.5 away from the boss plus an upward 0.6.
- When the dash ends the boss's sideways speed is cancelled.
- `cooldownTicks` (default `60` when left out) starts after the dash. `120` is about 12 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [teleport](teleport) · [slam](slam) · [Movement](Movement)
