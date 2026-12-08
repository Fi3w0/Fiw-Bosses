<!-- role: Area | summary: A tornado spawns on the target and drifts away from the boss, dragging players into it. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

After a short warning swirl around its target, the boss **conjures a tornado on that spot**. It then travels in a straight line away from the boss for several seconds. Players inside the funnel are dragged toward its centre and hurt every couple of seconds.

<!-- diagram: line length=72 width=8 label="tornado path" -->
![Hit area](images/moving_tornado-area.svg)

> [!TIP]
> **How players beat it:** leave the spot during the swirl warning, then keep out of the funnel's path. It does not steer, so step aside and let it pass. Moving away from the boss along its line is the worst direction.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `4.0` | 3 to 6 | Radius of the funnel at the top, in blocks. Players inside this distance (horizontally) are pulled and hurt. |
| `height` | `8.0` | 5 to 12 | Height of the funnel in blocks. Only players between the spawn height and this far above are affected. |
| `speed` | `0.4` | 0.2 to 0.8 | Blocks the tornado moves each step (about 4 blocks a second). Slow ones are easy to sidestep, fast ones sweep the arena. Negative values move it toward the boss. |
| `duration` | `180` | 100 to 240 | How long it travels after the windup, in steps. `180` is about 18 s. At the defaults it covers about 72 blocks. |
| `damage` | `2.0` | 1 to 5 | Damage dealt every 20 steps (about 2 s) to each player inside. It ignores armor. Multiplied by the boss's ability damage scale. |
| `pullStrength` | `0.8` | 0.4 to 1.2 | Horizontal pull toward the centre, applied every step. Every pull also lifts the player 0.25, and 0.15 more near the centre. Strong values hold players in place. |
| `windupTicks` | `20` | 15 to 40 | Warning swirl before the tornado appears, in steps. `20` is about 2 s. At least `1`, lower values are raised to `1`. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "moving_tornado", "cooldownTicks": 160 }
```

**Lazy twister** for an early phase: slow, weak pull, short trip.

```json
{
  "type": "moving_tornado",
  "cooldownTicks": 220,
  "params": { "speed": 0.25, "pullStrength": 0.5, "duration": 120, "windupTicks": 30 }
}
```

**Superstorm** for the last phase: wide, fast and strong.

```json
{
  "type": "moving_tornado",
  "cooldownTicks": 120,
  "params": {
    "radius": 5.5, "height": 10, "speed": 0.6, "duration": 200,
    "pullStrength": 1.0, "damage": 4, "windupTicks": 16
  }
}
```

## Timeline

<!-- timeline: Windup 2 | Tornado 18 | cooldown=16 -->
![Timeline](images/moving_tornado-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 160`. It counts every 2nd tick, so `160` is about 16 s, and it starts after the tornado ends.

## Details

- Hits players only, not creative or spectator. The damage is magic and lands once every 2 s while inside.
- Starts when the boss has a living target (no distance limit). The boss keeps moving and fighting, and looks at the target during the windup.
- During the windup a ring of purple particles circles the target's current position and follows it.
- When the windup ends the tornado appears at the target's position at that moment (half a block up). Its direction is the flat line from the boss to that spot, and it never changes.
- The tornado ignores terrain, so it flies through walls and does not follow the ground.
- The pull is applied every step (about 10 times a second) to anyone inside, so it is hard to walk out of. The damage tick is separate and lands once every 20 steps.
- The damage clock counts steps from the start of the cast, windup included. With the default windup of 20 the first hit lands 2 s after the tornado appears. With another windup it can land sooner or later.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the tornado ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [particle_tornado](particle_tornado) · [pull](pull) · [gravity_well](gravity_well)
