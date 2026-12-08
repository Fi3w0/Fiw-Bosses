<!-- role: Defense | summary: When badly hurt, the boss snaps back to where it stood seconds ago and recovers the health it had then. -->
![role: Defense](https://img.shields.io/badge/role-Defense-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss keeps a short record of where it stood and how much health it had. When its health drops to the trigger level, it **teleports back to the oldest spot in that record** and takes back the health it had there. This can undo a whole burst of damage, so use it as a one-time desperation move.

<!-- diagram: self label="rewind" -->
![Hit area](images/rewind-area.svg)

> [!TIP]
> **How players beat it:** do not spend all your damage in the few seconds before it fires. Expect the boss to reappear where it stood about 8 s earlier, and be ready there.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `delaySeconds` | `4.0` | 2 to 6 | How far back the boss rewinds. The code keeps `delaySeconds` x 20 samples, one per step, so the real delay is about double: `4.0` is about 8 s. Longer undoes more damage. At least 20 samples, about 2 s. |
| `triggerBelowPercent` | `0.5` | 0.2 to 0.6 | It fires only when health is at or below this fraction of max. `0.4` is 40%. |
| `healPercent` | `1.0` | 0.5 to 1.0 | Fraction of the old health that is restored. `0.5` is half of what it had. Health is never lowered by a rewind. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the rewind fires. `&` colour codes work. |

## Examples

**Default, with a taunt.**

```json
{ "type": "rewind", "cooldownTicks": 900, "params": { "taunt": "&5That never happened." } }
```

**Short memory** for an early phase: only a small undo.

```json
{
  "type": "rewind",
  "cooldownTicks": 1200,
  "params": { "delaySeconds": 2.5, "triggerBelowPercent": 0.3, "healPercent": 0.5 }
}
```

**Time lord** for a last phase: a long rewind with full recovery.

```json
{
  "type": "rewind",
  "cooldownTicks": 600,
  "params": { "delaySeconds": 5.5, "triggerBelowPercent": 0.4, "healPercent": 1.0 }
}
```

## Details

- **Who it affects:** only the boss itself. It is not a cast and locks nothing.
- **Starts when:** off cooldown, the record is full, and the boss is at or below `triggerBelowPercent` of its max health. No target needed.
- **Cooldown:** `cooldownTicks` counts about 2 game ticks per unit, so `900` is about 90 s. At least 1. If you leave it out, the default is `60`, about 6 s.
- **The record:** it fills while the boss is active and is cleared when the boss is not. After a rewind it is cleared and has to fill again, so back-to-back rewinds cannot happen even with a short cooldown. The first rewind of a fight needs a full record too.
- **What is restored:** position, and health only if `oldHealth x healPercent` (capped at max health) is higher than the current health.
- **Teleport:** the boss lands at the exact old position with no safety check, with a particle trail from where it was.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [second_wind](second_wind)
