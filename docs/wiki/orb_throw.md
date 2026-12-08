<!-- role: Ranged | summary: A green orb circles the boss, then is hurled at the target and explodes with knockback. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

A green orb spins around the boss for a few seconds, giving players time to react. Then the boss **hurls it in a straight line** at where the target was. It explodes on the first player it meets or at the end of its range, damaging and throwing back everyone close.

<!-- diagram: projectile range=22 blast=6 label="orb" -->
![Hit area](images/orb_throw-area.svg)

> [!TIP]
> **How players beat it:** sidestep once the orb is thrown. The aim is fixed at the moment of the throw, and the orb passes through walls. The blast fades with distance, so being near its edge costs little.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `orbitTime` | `50` | 30 to 70 | Time the orb circles the boss before the throw, in steps. `50` is about 5 s. This is the player's warning. `0` or less throws on the first step. |
| `speed` | `1.5` | 1 to 2.5 | Blocks the orb flies each step (about 15 blocks a second). Faster is harder to sidestep. At least `0.1`, lower values are raised to `0.1`. |
| `range` | `22.0` | 14 to 32 | How far the orb flies before it explodes on its own, in blocks. |
| `damage` | `12.0` | 6 to 18 | Damage at the centre of the blast. It ignores armor. Multiplied by the boss's ability damage scale. |
| `knockback` | `3.5` | 1.5 to 5 | Sideways push at the centre of the blast, fading to 0 at the edge. Players also get an upward push of 0.6 at the centre. |
| `explosionRadius` | `6.0` | 4 to 9 | Blast radius in blocks. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "orb_throw", "cooldownTicks": 140 }
```

**Lazy orb** for an early phase: long orbit, slow flight, small blast.

```json
{
  "type": "orb_throw",
  "cooldownTicks": 200,
  "params": { "orbitTime": 65, "speed": 1.1, "damage": 7, "explosionRadius": 4.5, "knockback": 2 }
}
```

**Wrecking orb** for the last phase: quick throw, fast, huge blast.

```json
{
  "type": "orb_throw",
  "cooldownTicks": 110,
  "params": { "orbitTime": 32, "speed": 2.2, "damage": 16, "explosionRadius": 8, "knockback": 4.5 }
}
```

## Timeline

<!-- timeline: Orbit 5 | Flight 1.5 | cooldown=14 -->
![Timeline](images/orb_throw-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 140`. It counts every 2nd tick, so `140` is about 14 s, and it starts after the explosion. The flight is the time to cover `range` at the default speed.

## Details

- Hits players only, not creative or spectator.
- Starts when the boss has a living target (no distance limit). The boss keeps moving, but keeps looking at the target while the orb orbits.
- During the orbit the orb is only particles and deals no damage.
- At the end of the orbit the orb leaves the boss at chest height, aimed at the target's chest. If the target is gone it flies in the boss's look direction. It never changes course.
- The orb explodes when any player is within 1.2 blocks of it. Creative and spectator players do not set it off.
- The blast hits players in a sphere of `explosionRadius`, measured from their feet. Damage falls off in a straight line from full `damage` at the centre to 0 at `explosionRadius`. No blocks are broken.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the explosion.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [tracking_orb](tracking_orb) · [fire_arrow](fire_arrow)
