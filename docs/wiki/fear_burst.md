<!-- role: Area | summary: Charges a ring, then bursts to shove everyone back and apply Darkness, Weakness and Slowness. -->
A Warden-style fear pulse. The boss stops and gathers a growing ring of soul particles, then releases a sonic burst around itself. Everything nearby takes a little magic damage, is pushed away, and gets Darkness, Weakness and Slowness.

**How players beat it:** Get outside the radius before the charge ends, or bring milk or a way to clear effects. The damage is small. The effects are the point.

| | |
|---|---|
| Hits | Any mob the boss may hit, including creative players. Friendly-fire settings apply. |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still |
| Starts when | Target within `radius` + 4 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `10.0` | Burst radius in blocks (a sphere around the boss). |
| `damage` | `4.0` | Magic damage to each victim. Ability multipliers apply. `0` or less = effects and knockback only. |
| `knockback` | `1.6` | Horizontal push away from the boss. A small upward push (0.25) is always added. |
| `windupTicks` | `24` | Charge before the burst, about 2.4 s. `0` bursts on the first step. |
| `darknessDuration` | `100` | Darkness I time in game ticks, so `100` is 5 s. `0` or less skips it. |
| `weaknessDuration` | `120` | Weakness I time in game ticks, `120` is 6 s. `0` or less skips it. |
| `slownessDuration` | `60` | Slowness II time in game ticks, `60` is 3 s. `0` or less skips it. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the charge starts. `&` colour codes work. |

## Example

```json
{ "type": "fear_burst", "cooldownTicks": 180, "params": { "radius": 12, "damage": 4, "knockback": 1.8, "darknessDuration": 120, "taunt": "&8Fear the dark." } }
```

## Details

- **Timing at the defaults:** the ring grows for about 2.4 s, the burst happens right after, and the cast ends about 0.8 s later (about 3.3 s in total). The cooldown starts then.
- **Effect durations are real game ticks.** They are not doubled by the half-speed rule.
- **No line of sight needed:** walls do not block the burst.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases), [Factions](Factions)
