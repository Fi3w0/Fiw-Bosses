<!-- role: Ranged | summary: Charges for under a second, then fires fireballs or arrows at the target. -->
The boss gathers sparks at its hand for about 0.8 s, then fires one or more projectiles at the target. Use it to give a boss something to do while players stay out of melee.

**How players beat it:** Strafe or break line of sight after the charge sparks start. Projectiles fly straight at where you stood when they were fired.

| | |
|---|---|
| Hits | Whatever the projectile hits (players, mobs, blocks). Friendly-fire settings apply. |
| Damage | The vanilla projectile's own damage. Not the ability damage multipliers. There is no damage setting. |
| Boss while casting | Keeps moving, but keeps looking at the target |
| Starts when | Target between 4 and 40 blocks away |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `projectile` | `"minecraft:small_fireball"` | `"minecraft:fireball"` fires a large exploding fireball, `"minecraft:arrow"` fires an arrow. Any other value fires a small fireball. |
| `count` | `1` | Projectiles per volley. `0` or less fires none. |
| `spread` | `5.0` | Random spread in degrees, only used when `count` is above 1. Arrows also use it as their aim inaccuracy even with a single shot. `0` is perfectly aimed. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks. Sent when the volley is fired, 25% of the time. `&` colour codes work. |

## Example

```json
{ "type": "ranged_projectile", "cooldownTicks": 60, "params": { "projectile": "minecraft:small_fireball", "count": 3, "spread": 10.0, "taunt": "&6Burn!" } }
```

## Details

- The charge is 8 steps (about 0.8 s) and the projectiles launch at the end. The ability then lasts 5 more steps, about 1.3 s in total.
- The aim is taken at launch time at the target's middle height, so a moving target can dodge.
- Fireball strength is the vanilla one (large fireball power 1). Arrows have base damage 2.5 and fly at speed 1.6, so a hit is around 4 damage before armor. Arrow damage and fire effects follow normal vanilla rules.
- The charge sparks are flame and smoke if the id contains "fireball", and enchant sparks otherwise.
- `cooldownTicks` (default `60` when left out) starts when the volley ends. `60` is about 6 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [meteor](meteor), [beam](beam), [slash_wave](slash_wave)
