<!-- role: Area | summary: A tornado spawns on the target and drifts away from the boss, dragging players into it. -->
After a short warning swirl around its target, the boss conjures a tornado on that spot. It then travels in a straight line away from the boss for several seconds. Players inside the funnel are dragged toward its centre and hurt every couple of seconds.

**How players beat it:** Leave the spot during the swirl warning, then keep out of the funnel's path. It does not steer, so step aside and let it pass. Moving away from the boss along its line is the worst direction.

| | |
|---|---|
| Hits | Players only, not creative or spectator |
| Damage | Magic, ignores armor, once every 2 s while inside |
| Boss while casting | Keeps moving and fighting, and looks at the target during the windup |
| Starts when | The boss has a living target (no distance limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `4.0` | Radius of the funnel at the top, in blocks. Players inside this distance (horizontally) are pulled and hurt. |
| `height` | `8.0` | Height of the funnel in blocks. Only players between the spawn height and this far above are affected. |
| `speed` | `0.4` | Blocks the tornado moves each step (about 4 blocks a second). Negative values move it toward the boss. |
| `duration` | `180` | How long it travels after the windup, in steps. `180` is about 18 s. At the defaults it covers about 72 blocks. |
| `damage` | `2.0` | Damage dealt every 20 steps (about 2 s) to each player inside. Multiplied by the boss's ability damage scale. |
| `pullStrength` | `0.8` | Horizontal pull toward the centre, applied every step. Every pull also lifts the player 0.25, and 0.15 more near the centre. Strong values hold players in place. |
| `windupTicks` | `20` | Warning swirl before the tornado appears, in steps. `20` is about 2 s. Minimum `1`, lower values are raised to `1`. |

## Example

```json
{ "type": "moving_tornado", "cooldownTicks": 160, "params": { "radius": 4, "height": 8, "speed": 0.4, "duration": 180, "pullStrength": 0.8, "damage": 2, "windupTicks": 20 } }
```

## Details

- During the windup a ring of purple particles circles the target's current position and follows it.
- When the windup ends the tornado appears at the target's position at that moment (half a block up). Its direction is the flat line from the boss to that spot, and it never changes.
- The tornado ignores terrain, so it flies through walls and does not follow the ground.
- The pull is applied every step (about 10 times a second) to anyone inside, so it is hard to walk out of. The damage tick is separate and lands once every 20 steps.
- The damage clock counts steps from the start of the cast, windup included. With the default windup of 20 the first hit lands 2 s after the tornado appears. With another windup it can land sooner or later.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the tornado ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [particle_tornado](particle_tornado), [pull](pull), [gravity_well](gravity_well)
