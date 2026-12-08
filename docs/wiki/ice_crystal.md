<!-- role: Control | summary: A snowflake of ice crystals around the boss slows everyone, and freezes those standing close. -->
The boss stops and gathers frost for a moment. Then a six-armed snowflake of crystals bursts out around it. Every player inside the area takes damage and is slowed. Players close to the boss are nearly frozen in place for a moment.

**How players beat it:** Stay outside `radius` when the windup ends, or stand outside `centerRadius` to only take the slow. Breaking line of sight does not help, only distance does. The blast lands once at the end of the windup, so you can dodge it by leaving before then.

| | |
|---|---|
| Hits | Players only, not creative or spectator |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still for the windup and the whole crystal duration |
| Starts when | Target within `radius` + 4 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `10.0` | Half-width of the square hit area, in blocks (3 blocks up, 2 down). Also sets the start distance (`radius` + 4). |
| `centerRadius` | `4.0` | Players within this distance of the boss get the hard freeze instead of the plain slow. |
| `damage` | `8.0` | Damage to every player hit. Multiplied by the boss's ability damage scale. |
| `slowDuration` | `60` | Slowness IV on players outside `centerRadius`, in real ticks. `60` is 3 s. |
| `freezeDuration` | `30` | Slowness VIII and Mining Fatigue III on players inside `centerRadius`, in real ticks. `30` is 1.5 s. |
| `windupTicks` | `15` | Windup before the burst, in steps. `15` is about 1.5 s. `0` or less bursts on the first step. |
| `duration` | `100` | How long the crystals stay after the burst, in steps. `100` is about 10 s. Only visual, but the boss stays locked for this time. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "ice_crystal", "cooldownTicks": 220, "params": { "radius": 10, "centerRadius": 4, "damage": 9, "slowDuration": 65, "freezeDuration": 32, "taunt": "&bFrost takes you." } }
```

## Details

- Damage and effects are applied once, at the end of the windup. The crystals that follow are only particles and do not hurt.
- Inner players also lose their horizontal speed at that moment. Falling or rising speed is kept.
- The hit area is a box around the boss, not a circle, so the corners reach farther than `radius`. `centerRadius` is a true distance.
- The boss is locked in place for the windup plus `duration`. At the defaults that is about 11.5 s of standing still, so a shorter `duration` makes the boss less passive.
- A glass-break sound ends the cast.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the cast ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [freeze](freeze), [shockwave](shockwave)
