<!-- role: Ranged | summary: A green orb circles the boss, then is hurled at the target and explodes with knockback. -->
A green orb spins around the boss for a few seconds, giving players time to react. Then the boss hurls it in a straight line at where the target was. It explodes on the first player it meets or at the end of its range, damaging and throwing back everyone close.

**How players beat it:** Sidestep once the orb is thrown. The aim is fixed at the moment of the throw, and the orb passes through walls. The blast fades with distance, so being near its edge costs little.

| | |
|---|---|
| Hits | Players only, not creative or spectator |
| Damage | Magic, ignores armor. Falls off in a straight line from full `damage` at the centre to 0 at `explosionRadius`. |
| Boss while casting | Keeps moving, but keeps looking at the target while the orb orbits |
| Starts when | The boss has a living target (no distance limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `orbitTime` | `50` | Time the orb circles the boss before the throw, in steps. `50` is about 5 s. `0` or less throws on the first step. |
| `speed` | `1.5` | Blocks the orb flies each step (about 15 blocks a second). Keep it above `0`: at `0` or less the orb never moves and never explodes. |
| `range` | `22.0` | How far the orb flies before it explodes on its own, in blocks. |
| `damage` | `12.0` | Damage at the centre of the blast. Multiplied by the boss's ability damage scale. |
| `knockback` | `3.5` | Sideways push at the centre of the blast, fading to 0 at the edge. Players also get an upward push of 0.6 at the centre. |
| `explosionRadius` | `6.0` | Blast radius in blocks. |

## Example

```json
{ "type": "orb_throw", "cooldownTicks": 140, "params": { "orbitTime": 50, "speed": 1.5, "range": 22, "damage": 12, "knockback": 3.5, "explosionRadius": 6 } }
```

## Details

- During the orbit the orb is only particles and deals no damage.
- At the end of the orbit the orb leaves the boss at chest height, aimed at the target's chest. If the target is gone it flies in the boss's look direction. It never changes course.
- The orb explodes when any player is within 1.2 blocks of it. Creative and spectator players do not set it off.
- The blast hits players in a sphere of `explosionRadius`, measured from their feet. No blocks are broken.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the explosion.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [tracking_orb](tracking_orb), [fire_arrow](fire_arrow)
