<!-- role: Ranged | summary: A purple orb circles the boss and fires straight shots at the nearest player. -->
A purple orb circles the boss for a long time. Every few seconds it fires one bolt at the nearest player within 25 blocks, whether or not that player is the boss's target. The boss keeps fighting normally the whole time.

**How players beat it:** The bolts fly straight at where you stood when they were fired and do not turn. Keep moving sideways, or put a few blocks between you and the line. Walls do not stop them.

| | |
|---|---|
| Hits | Players only, not creative or spectator |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a living target (no distance limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `duration` | `220` | How long the orb stays, in steps. `220` is about 22 s. |
| `fireRate` | `35` | Steps between shots. `35` is about 3.5 s. The first shot comes after one full interval. Minimum `1`, lower values are raised to `1`. |
| `damage` | `10.0` | Damage per bolt. Multiplied by the boss's ability damage scale. |
| `projectileSpeed` | `1.6` | Blocks a bolt flies each step (about 16 blocks a second). Keep it above `0`. |
| `projectileRange` | `22.0` | How far a bolt flies before it fades, in blocks. |
| `orbRadius` | `2.0` | Distance of the orb from the boss while it circles, in blocks. |

## Example

```json
{ "type": "tracking_orb", "cooldownTicks": 200, "params": { "orbRadius": 2.5, "fireRate": 30, "projectileSpeed": 1.2, "projectileRange": 22, "damage": 8, "duration": 300 } }
```

## Details

- The orb circles the boss at about 1.5 blocks up, drifting slightly up and down. It is not a figure-eight.
- To pick a victim it looks for non-creative, non-spectator players within 25 blocks around the boss (and 10 up or down). The closest one is shot at. If nobody qualifies, no shot is fired.
- The bolt starts at the orb and flies in a straight line at the victim's chest height at the moment of firing. It does not home in.
- A bolt hits the first player inside a box 1.2 blocks wide around it and then disappears. It passes through blocks.
- Bolts already in the air when the ability ends vanish.
- The ability holds no movement or look locks, so it runs alongside other abilities.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the orb disappears.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [orbital](orbital), [orb_throw](orb_throw)
