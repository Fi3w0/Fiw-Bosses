<!-- role: Melee | summary: A quick sweeping slash in front of the boss that damages and shoves everything in the arc. -->
![role: Melee](https://img.shields.io/badge/role-Melee-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss stops, sparkles gather for a moment, then it **swings a cone-shaped slash** in front of it. Everything inside the cone takes damage and is pushed back. Use it as the boss's close-range bread and butter, with a short cooldown.

<!-- diagram: cone radius=4 angle=90 label="slash" -->
![Hit area](images/melee_slash-area.svg)

> [!TIP]
> **How players beat it:** stay out of the cone (behind or to the side of the boss) or step out of range during the half-second windup.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `range` | `4.0` | 3 to 6 | Reach in blocks. The target must be this close to start, and only entities this close can be hit. Raise it for a boss with a long weapon. No clamp. |
| `arc` | `90.0` | 60 to 150 | Full width of the cone in degrees (half to each side of where the boss looks). `360` hits all around, `0` only hits things exactly in line. The cone is 3D, so it also limits how far above or below the boss you can be hit. Wider means fewer safe spots. |
| `damage` | `10.0` | 5 to 16 | Damage per hit, reduced by armor. Scaled by the phase and variant ability multipliers. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks. Only sent after the slash hit something, and then only 30% of the time. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{"type": "melee_slash", "cooldownTicks": 60, "params": {"taunt": "&7Feel my blade."}}
```

**Early phase:** narrow, weak and slow to repeat.

```json
{
  "type": "melee_slash",
  "cooldownTicks": 80,
  "params": {
    "range": 3.5,
    "arc": 70.0,
    "damage": 6.0
  }
}
```

**Last phase:** wide, long and fast to repeat.

```json
{
  "type": "melee_slash",
  "cooldownTicks": 30,
  "params": {
    "range": 5.0,
    "arc": 140.0,
    "damage": 14.0
  }
}
```

## Timeline

<!-- timeline: Windup 0.5 | Recovery 0.7 | cooldown=6 -->
![Timeline](images/melee_slash-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 60` (the default when left out). The windup and the slash are counted in 0.1 s steps.

## Details

- Hits any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions).
- Starts when the target is within `range` blocks. While casting the boss stands still and keeps facing the target.
- The whole move lasts 12 steps, about 1.2 s. Enchant sparks show for the first 4 steps, and the slash lands at step 5, about 0.5 s after it starts.
- Knockback is fixed: a push of 0.7 away from the boss plus a small hop. There is no knockback setting.
- The check uses where the boss is looking at the moment of the swing, not where it was looking when it started.
- `cooldownTicks` (default `60` when left out) starts counting when the move ends. `40` is about 4 s.
- Because it only locks movement and looking, a boss with this and a higher priority ability will let the other one interrupt it. See [Abilities](Abilities).

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [aoe_smash](aoe_smash) · [slam](slam) · [Phases](Phases)
