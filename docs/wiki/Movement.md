Movement decides how the boss behaves around its target: charging in, circling, backing off, teleporting or hovering. You pick a style with the `movement` field and set the walking pace with `speed`.

```json
{
  "id": "duelist",
  "displayName": "&bDuelist",
  "speed": 0.32,
  "movement": "hit_and_run",
  "phases": [ {} ]
}
```

## Movement modes

If `movement` is missing it is `"side"`. An unknown name also falls back to `"side"` and `/boss validate` warns about it. The names are not case sensitive.

| Mode | What the boss does |
|------|--------------------|
| `side` (or `normal`) | The default. Chases the target and, between 2 and 7 blocks away, circles sideways while closing in, then goes into melee range. |
| `vanilla` | No extra movement. Plain Minecraft chasing and melee. |
| `hit_and_run` | Closes in. Once it is within about 3.4 blocks it backs away roughly 8 blocks for about 2 s, then comes in again. Between 3.4 and 5.5 blocks it circles. |
| `guard_point` | Remembers the spot where it was when it first got a target and fights near it. If the boss gets more than 22 blocks from that spot, or the target more than 20, it walks back. Past 30 blocks it drops the target. Chases the target when it is more than 9 blocks away. |
| `phase_walk` | Circles like `side`, and every 4 to 7 s, when the target is 3 to 18 blocks away, teleports to a spot 3 to 6.5 blocks from the target. The landing spot is always checked, so it never appears inside blocks. |
| `hover` | Floats without gravity about 2 blocks above the target, circling it and keeping between about 4.5 and 8 blocks away. It does not move through blocks. |
| `sniper` | Keeps its distance. Under 10 blocks it backs away, over 22 it comes closer, and in between it strafes and watches the target. |
| `berserk` | Behaves like `side` while above 35% health, then charges straight at the target at high speed. |

Minions have two more modes, `follow_boss` and `static`, see [Minions](Minions).

Things that apply to every mode:

- Movement only runs while the boss has a target and its fight is active.
- While an ability that holds the boss in place is running (a channelled attack, a dash), the movement mode pauses so it does not fight the ability.
- Movement never adds damage. A boss with `attackDamage` `0` stays harmless in melee.
- In water, `side`, `vanilla`, `berserk`, `phase_walk` and `hit_and_run` (while not retreating) can swim straight at the target when the boss has `fluid.canSwim`, see [Water and Lava](Water-and-Lava).

## Speed

`speed` is the base walking speed. `speedMultiplier` in a [phase](Phases) multiplies it.

| Speed | Roughly |
|-------|---------|
| `0.1` | A walking player |
| `0.13` | A sprinting player |
| `0.23` | A zombie |
| `0.3` | The default for a boss |

`berserk` below 35% health chases faster than the `speed` number alone suggests.

## Path finding

How a boss finds a route to its target is a separate setting, `pathfinding`. See [Path Finding](Path-Finding).

**Works on:** every version and loader.

**See also:** [Boss Fields](Boss-Fields), [Phases](Phases), [Water and Lava](Water-and-Lava), [Troubleshooting](Troubleshooting)
