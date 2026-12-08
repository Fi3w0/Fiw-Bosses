<!-- role: Ranged | summary: Charges a spinning ring, then fires a fast beam that hurts and drags players. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss turns to face its target and **charges a growing, spinning ring of light** in front of itself. When the charge ends it fires a fast particle beam in a straight line. Every player the beam touches takes magic damage and is thrown along the beam, and players near the boss are slowed during the charge.

<!-- diagram: projectile range=20 blast=1.2 label="beam" -->
![Hit area](images/singularity_cannon-area.svg)

> [!TIP]
> **How players beat it:** the beam aims at where you stand the moment the charge ends, then flies straight. Step sideways during the last second of the charge, and leave the 20 block slow zone if you can.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `chargeTime` | `30` | 20 to 50 | Charge before the beam, about 3 s. This is the players' warning: `20` is 2 s (hard), `50` is 5 s (easy). At least 1. |
| `damage` | `25.0` | 12 to 40 | Magic damage to each player the beam touches, once per cast. Ability multipliers apply. `0` makes it a pure push. |
| `range` | `20.0` | 15 to 40 | How far the beam travels before it ends in an explosion effect. `0` or less ends it after its first step. |
| `beamWidth` | `1.2` | 0.8 to 2.5 | Half-size of the beam's hit box in blocks (a cube of this radius around the beam point). Bigger is harder to sidestep. |
| `beamSpeed` | `3.0` | 2 to 5 | Blocks the beam moves per step, so about 1.5 blocks per game tick (30 blocks per second). Raise it and the beam crosses the arena before anyone can react to it. At least `0.1`. |

This ability has no `taunt` setting.

## Examples

**Default.** The simplest useful entry.

```json
{ "type": "singularity_cannon", "cooldownTicks": 180 }
```

**Slow cannon** for an early phase: long charge, lower damage.

```json
{
  "type": "singularity_cannon",
  "cooldownTicks": 240,
  "params": { "chargeTime": 45, "damage": 15, "beamSpeed": 2.5 }
}
```

**Overcharged** for the last phase: short charge, wide, fast and long.

```json
{
  "type": "singularity_cannon",
  "cooldownTicks": 140,
  "params": { "chargeTime": 22, "damage": 35, "range": 30, "beamWidth": 2.0, "beamSpeed": 4.5 }
}
```

## Timeline

<!-- timeline: Charge 3 | Beam 0.7 | cooldown=18 -->
![Timeline](images/singularity_cannon-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 180`. The cooldown starts when the beam ends.

## Details

- **Who is hit:** players only, including creative players (they take no damage but are still pushed). Friendly-fire settings do not apply.
- **Starts when:** the boss has a living target, at any distance. `range` is only the beam length.
- **Boss while casting:** it keeps moving and fighting, but turns to face the target during the charge (full speed turning).
- **Slow zone:** every 10 steps (about 1 s) the boss gives Slowness II for about 0.75 s to every survival or adventure player within a fixed 20 blocks of it. This radius does not depend on `range`. Creative and spectator players are not slowed.
- **Aim:** the direction is locked at the end of the charge, at the target's body height. If the target is gone, it fires along the boss's look direction.
- **Beam:** it starts at the boss's chest, moves `beamSpeed` blocks per step and passes through blocks. At the defaults it covers 20 blocks in about 0.7 s.
- **Hits:** each player is hit once per cast. A hit pushes the player forward along the beam at speed 2 with a small upward push (30% of the beam's vertical part).

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [Factions](Factions)
