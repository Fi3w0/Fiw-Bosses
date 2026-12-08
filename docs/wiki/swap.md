<!-- role: Mobility | summary: Instantly trades places with the target. -->
The boss and its current target swap positions in a burst of portal particles. Use it to drag a player into the middle of the boss's area abilities, or to break up players who stay at range.

**How players beat it:** Do not stand near an area attack's windup. The swap does no damage by itself, but you land where the boss was and the boss lands where you were.

| | |
|---|---|
| Hits | Its current target (usually a player), by moving it. No damage. |
| Damage | None |
| Boss while casting | Instant, keeps moving and fighting afterwards |
| Starts when | Target between `minDistance` and `maxDistance` blocks away |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `minDistance` | `3.0` | Does not swap if the target is closer than this (3D distance). `0` allows it at any close range. |
| `maxDistance` | `20.0` | Does not swap if the target is farther than this. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when a swap happens. `&` colour codes work. |

## Example

```json
{ "type": "swap", "cooldownTicks": 90, "params": { "maxDistance": 20.0, "minDistance": 4.0, "taunt": "&5&lSurprise!" } }
```

## Details

- The swap is exact: the boss takes the target's position and the target takes the boss's old position. Nothing checks whether the boss's old spot is safe for the target.
- If the boss would not fit at the target's spot (a large boss in a small gap), nothing happens, no taunt is sent, and the cooldown still starts.
- Both spots get portal and smoke bursts and an Enderman sound at a lower and a higher pitch.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `90` is about 9 s.
- It holds no locks, so it runs alongside other abilities and pairs well with a quick area attack.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [teleport](teleport), [pull](pull), [aoe_smash](aoe_smash)
