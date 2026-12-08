<!-- role: Defense | summary: When badly hurt, the boss snaps back to where it stood seconds ago and recovers the health it had then. -->
The boss keeps a short record of where it stood and how much health it had. When its health drops to the trigger level, it teleports back to the oldest spot in that record and takes back the health it had there. This can undo a whole burst of damage, so use it as a one-time desperation move.

**How players beat it:** Do not spend all your damage in the few seconds before it fires. Expect the boss to reappear where it stood about 8 s earlier, and be ready there.

| | |
|---|---|
| Hits | Only the boss itself. |
| Damage | None |
| Boss while casting | Not a cast. It runs all the time the boss is active and locks nothing. |
| Starts when | Off cooldown, the record is full, and the boss is at or below `triggerBelowPercent` of its max health. No target needed. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `delaySeconds` | `4.0` | How far back the boss rewinds. The code keeps `delaySeconds` x 20 samples, one per step, so the real delay is about double: `4.0` is about 8 s. Minimum 20 samples, about 2 s. |
| `triggerBelowPercent` | `0.5` | It fires only when health is at or below this fraction of max. `0.4` = 40%. |
| `healPercent` | `1.0` | Fraction of the old health that is restored. `0.5` = half of what it had. Health is never lowered by a rewind. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the rewind fires. `&` colour codes work. |

## Example

```json
{ "type": "rewind", "cooldownTicks": 900, "params": { "delaySeconds": 5, "triggerBelowPercent": 0.4, "healPercent": 1.0, "taunt": "&5That never happened." } }
```

## Details

- **Cooldown:** `cooldownTicks` counts about 2 game ticks per unit, so `900` is about 90 s. Minimum 1. If you leave it out, the default is `60`, about 6 s.
- **The record:** it fills while the boss is active and is cleared when the boss is not. After a rewind it is cleared and has to fill again, so back-to-back rewinds cannot happen even with a short cooldown. The first rewind of a fight needs a full record too.
- **What is restored:** position, and health only if `oldHealth x healPercent` (capped at max health) is higher than the current health.
- **Teleport:** the boss lands at the exact old position with no safety check, with a particle trail from where it was.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases)
