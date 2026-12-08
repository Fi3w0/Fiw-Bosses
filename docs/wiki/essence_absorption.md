<!-- role: Ranged | summary: A slow soul orb that weakens the player it hits, heals the boss, and then hunts for more. -->
The boss fires a slow soul orb at its target. On a hit the player takes damage and Weakness II, and the boss heals. An orb that flies its full range without a hit starts steering toward the nearest player for a while, so a miss is not the end.

**How players beat it:** The orb is slow. Sidestep it, and keep moving afterwards, because once it passes its range it turns toward you slowly (at most 5 degrees per step). Walls do not stop it.

| | |
|---|---|
| Hits | One player at a time (the first one the orb touches), not creative or spectator |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving, but keeps looking at the target during the windup |
| Starts when | Target within `range` blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `projectileSpeed` | `0.35` | Blocks the orb moves each step (about 3.5 blocks a second). Keep it above `0`. |
| `healAmount` | `6.0` | Health the boss recovers when the orb hits, in HP (2 HP is one heart). The boss's maximum health is never exceeded. |
| `damage` | `8.0` | Damage to the player hit. Multiplied by the boss's ability damage scale. |
| `weaknessDuration` | `120` | Length of Weakness II on the player hit, in real ticks. `120` is 6 s. |
| `searchDuration` | `80` | How long the orb homes in after its range ends, in steps. `80` is about 8 s. |
| `range` | `20.0` | Two uses: the target must be within this distance to start, and the orb flies this many blocks in a straight line before it starts homing in. |

## Example

```json
{ "type": "essence_absorption", "cooldownTicks": 200, "params": { "projectileSpeed": 0.35, "healAmount": 6, "damage": 8, "weaknessDuration": 120, "searchDuration": 80, "range": 20 } }
```

## Details

- The windup is a fixed 15 steps (about 1.5 s). The orb is then aimed at the target's body and flies straight.
- The orb checks for players in a box 1 block wide. The first player it touches takes the hit. The hit ends the ability.
- At the defaults the straight flight takes about 5.7 s, then up to 8 s of homing. The homing turns toward the nearest valid player within 15 blocks of the orb (not just the boss's target), 5 degrees at most per step.
- If no player is near, the orb keeps flying in its last direction until the search time ends.
- The boss heals the full `healAmount` on every hit.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the orb ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [heal](heal), [sacrifice_minion](sacrifice_minion)
