<!-- role: Ranged | summary: Charges for under a second, then fires fireballs or arrows at the target. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: vanilla](https://img.shields.io/badge/damage-vanilla%20projectile-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss gathers sparks at its hand for about 0.8 s, then **fires one or more projectiles** at the target. Use it to give a boss something to do while players stay out of melee.

<!-- diagram: projectile range=40 blast=1 label="fireball" -->
![Hit area](images/ranged_projectile-area.svg)

> [!TIP]
> **How players beat it:** strafe or break line of sight after the charge sparks start. Projectiles fly straight at where you stood when they were fired.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `projectile` | `"minecraft:small_fireball"` |  | `"minecraft:fireball"` fires a large exploding fireball, `"minecraft:arrow"` fires an arrow. Any other value fires a small fireball. |
| `count` | `1` | 1 to 5 | Projectiles per volley. At least `1` (lower values are raised to 1). More projectiles are harder to dodge. |
| `spread` | `5.0` | 0 to 15 | Random spread in degrees, only used when `count` is above 1. Arrows also use it as their aim inaccuracy even with a single shot. `0` is perfectly aimed. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks. Sent when the volley is fired, 25% of the time. `&` colour codes work. |

## Examples

**Default, with a taunt.** One small fireball at a time.

```json
{"type": "ranged_projectile", "cooldownTicks": 60, "params": {"taunt": "&6Burn!"}}
```

**Early phase:** a single, slow arrow.

```json
{
  "type": "ranged_projectile",
  "cooldownTicks": 100,
  "params": {
    "projectile": "minecraft:arrow"
  }
}
```

**Last phase:** a wide fan of small fireballs.

```json
{
  "type": "ranged_projectile",
  "cooldownTicks": 50,
  "params": {
    "count": 5,
    "spread": 12.0,
    "taunt": "&6&lBurn, all of you!"
  }
}
```

## Timeline

<!-- timeline: Charge 0.8 | Recovery 0.5 | cooldown=6 -->
![Timeline](images/ranged_projectile-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 60`, counted when the volley ends.

## Details

- Hits whatever the projectile hits (players, mobs, blocks). Friendly-fire settings apply. Damage is the vanilla projectile's own, not the ability damage multipliers. There is no damage setting.
- Starts when the target is between 4 and 40 blocks away. The boss keeps moving, but keeps looking at the target.
- The charge is 8 steps (about 0.8 s) and the projectiles launch at the end. The ability then lasts 5 more steps, about 1.3 s in total.
- The aim is taken at launch time at the target's middle height, so a moving target can dodge.
- Fireball strength is the vanilla one (large fireball power 1). Arrows have base damage 2.5 and fly at speed 1.6, so a hit is around 4 damage before armor. Arrow damage and fire effects follow normal vanilla rules.
- The charge sparks are flame and smoke if the id contains "fireball", and enchant sparks otherwise.
- `cooldownTicks` (default `60` when left out) starts when the volley ends. `60` is about 6 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [meteor](meteor) · [beam](beam) · [slash_wave](slash_wave)
