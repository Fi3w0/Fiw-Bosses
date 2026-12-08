<!-- role: Mobility | summary: Roars, locks onto a spot, then rams straight through everything in the way. -->
The boss stops and roars for about 1 s, then dashes in a straight line toward where the target was and damages and launches everything it touches. Use it to punish players who stand at medium distance.

**How players beat it:** Sidestep during the 1 s roar. The dash line is fixed when the roar starts, so moving out of the line makes the boss miss.

| | |
|---|---|
| Hits | Any living entity the boss may hit that it touches (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still during the roar, then dashes. It cannot steer or look elsewhere. |
| Starts when | Target between 5 and `distance` + 5 blocks away |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `speed` | `1.5` | Dash speed. Each step the boss is pushed at `speed x 0.5` blocks, and the dash is timed from it. Higher means a faster, shorter dash in time. `0` or less is not meaningful, keep it above 0. |
| `damage` | `15.0` | Damage to each entity hit, once per charge. Scaled by the phase and variant ability multipliers. |
| `distance` | `10.0` | About how far the dash goes. Also sets the start range: the target must be 5 to `distance` + 5 blocks away. Values under 0 mean it never starts. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the roar starts. `&` colour codes work. |

## Example

```json
{ "type": "charge", "cooldownTicks": 120, "params": { "speed": 1.8, "damage": 18.0, "distance": 12.0, "taunt": "&cRun!" } }
```

## Details

- Windup is a fixed 10 steps, about 1 s, where the boss is held in place. Then the dash lasts `distance / (speed x 0.5)` steps, limited to 5 to 30 steps (0.5 to 3 s). With the defaults that is 13 steps, about 1.3 s.
- The direction is set at the start of the windup and never changes, even if the target moves. It aims in the horizontal plane of the target's position, not around obstacles.
- The hit box is the boss's own box plus 0.8 blocks on every side. Each entity is hit once per charge.
- Knockback is fixed: 1.5 away from the boss plus an upward 0.6.
- When the dash ends the boss's sideways speed is cancelled.
- `cooldownTicks` (default `60` when left out) starts after the dash. `120` is about 12 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [teleport](teleport), [slam](slam), [Movement](Movement)
