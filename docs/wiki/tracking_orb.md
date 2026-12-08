<!-- role: Ranged | summary: A purple orb circles the boss and fires straight shots at the nearest player. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

A purple orb circles the boss for a long time. Every few seconds it **fires one bolt at the nearest player** within 25 blocks, whether or not that player is the boss's target. The boss keeps fighting normally the whole time, so it adds steady pressure on players who hang back.

<!-- diagram: projectile range=22 blast=1 label="bolt" -->
![Hit area](images/tracking_orb-area.svg)

> [!TIP]
> **How players beat it:** the bolts fly straight at where you stood when they were fired and do not turn. Keep moving sideways, or put a few blocks between you and the line. Walls do not stop them.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `duration` | `220` | 150 to 400 | How long the orb stays, in steps. `220` is about 22 s. |
| `fireRate` | `35` | 20 to 60 | Steps between shots. `35` is about 3.5 s. Lower means more bolts. The first shot comes after one full interval. At least `1`, lower values are raised to `1`. |
| `damage` | `10.0` | 4 to 14 | Damage per bolt. It ignores armor. Multiplied by the boss's ability damage scale. |
| `projectileSpeed` | `1.6` | 1 to 2.5 | Blocks a bolt flies each step (about 16 blocks a second). Faster is harder to dodge. Keep it above `0`. |
| `projectileRange` | `22.0` | 15 to 30 | How far a bolt flies before it fades, in blocks. |
| `orbRadius` | `2.0` | 1.5 to 3.5 | Distance of the orb from the boss while it circles, in blocks. Only changes how it looks. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "tracking_orb", "cooldownTicks": 200 }
```

**Lazy watcher** for an early phase: few, slow bolts.

```json
{
  "type": "tracking_orb",
  "cooldownTicks": 260,
  "params": { "fireRate": 55, "damage": 6, "projectileSpeed": 1.1, "duration": 160 }
}
```

**Sentry** for the last phase: fast fire for a long time.

```json
{
  "type": "tracking_orb",
  "cooldownTicks": 180,
  "params": { "fireRate": 22, "damage": 9, "projectileSpeed": 2.2, "duration": 360 }
}
```

## Timeline

<!-- timeline: Orb 22 | cooldown=20 -->
![Timeline](images/tracking_orb-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 200`. It counts every 2nd tick, so `200` is about 20 s, and it starts after the orb disappears. The orb fires a bolt about every 3.5 s while it lasts.

## Details

- Hits players only, not creative or spectator.
- Starts when the boss has a living target (no distance limit). The boss keeps moving and fighting.
- The orb circles the boss at about 1.5 blocks up, drifting slightly up and down. It is not a figure-eight.
- To pick a victim it looks for non-creative, non-spectator players within 25 blocks around the boss (and 10 up or down). The closest one is shot at. If nobody qualifies, no shot is fired.
- The bolt starts at the orb and flies in a straight line at the victim's chest height at the moment of firing. It does not home in.
- A bolt hits the first player inside a box 1.2 blocks wide around it and then disappears. It passes through blocks.
- Bolts already in the air when the ability ends vanish.
- The ability holds no movement or look locks, so it runs alongside other abilities.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the orb disappears.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [orbital](orbital) · [orb_throw](orb_throw)
