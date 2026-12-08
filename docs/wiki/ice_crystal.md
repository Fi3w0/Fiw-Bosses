<!-- role: Control | summary: A snowflake of ice crystals around the boss slows everyone, and freezes those standing close. -->
![role: Control](https://img.shields.io/badge/role-Control-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss stops and gathers frost for a moment. Then **a six-armed snowflake of crystals bursts out** around it. Every player inside the area takes damage and is slowed. Players close to the boss are nearly frozen in place for a moment.

<!-- diagram: circle radius=10 label="frost burst" -->
![Hit area](images/ice_crystal-area.svg)

> [!TIP]
> **How players beat it:** stay outside `radius` when the windup ends, or stand outside `centerRadius` to only take the slow. Breaking line of sight does not help, only distance does. The blast lands once at the end of the windup, so you can dodge it by leaving before then.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `10.0` | 6 to 14 | Half-width of the square hit area, in blocks (3 blocks up, 2 down). Also sets the start distance (`radius` + 4). |
| `centerRadius` | `4.0` | 2 to 6 | Players within this distance of the boss get the hard freeze instead of the plain slow. Bigger punishes melee more. |
| `damage` | `8.0` | 4 to 14 | Damage to every player hit. It ignores armor. Multiplied by the boss's ability damage scale. |
| `slowDuration` | `60` | 40 to 100 | Slowness IV on players outside `centerRadius`, in real ticks. `60` is 3 s. At least `1`, lower values are raised to `1`. |
| `freezeDuration` | `30` | 20 to 60 | Slowness VIII and Mining Fatigue III on players inside `centerRadius`, in real ticks. `30` is 1.5 s. At least `1`, lower values are raised to `1`. |
| `windupTicks` | `15` | 10 to 25 | Windup before the burst, in steps. `15` is about 1.5 s. This is the player's warning. `0` or less bursts on the first step. |
| `duration` | `100` | 40 to 120 | How long the crystals stay after the burst, in steps. `100` is about 10 s. Only visual, but the boss stays locked for this time. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test in your arena.

```json
{ "type": "ice_crystal", "cooldownTicks": 220, "params": { "taunt": "&bFrost takes you." } }
```

**Light frost** for an early phase: small, slow warning, short lock.

```json
{
  "type": "ice_crystal",
  "cooldownTicks": 260,
  "params": { "radius": 7, "damage": 5, "windupTicks": 22, "duration": 50 }
}
```

**Deep winter** for the last phase: wide and long effects.

```json
{
  "type": "ice_crystal",
  "cooldownTicks": 180,
  "params": {
    "radius": 12, "centerRadius": 5, "damage": 11,
    "slowDuration": 90, "freezeDuration": 50, "windupTicks": 12
  }
}
```

## Timeline

<!-- timeline: Windup 1.5 | Crystals 10 | cooldown=22 -->
![Timeline](images/ice_crystal-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 220`. It counts every 2nd tick, so `220` is about 22 s, and it starts after the cast ends.

## Details

- Hits players only, not creative or spectator.
- Starts when the target is within `radius` + 4 blocks. The boss stands still for the windup and the whole crystal duration.
- Damage and effects are applied once, at the end of the windup. The crystals that follow are only particles and do not hurt.
- Inner players also lose their horizontal speed at that moment. Falling or rising speed is kept.
- The hit area is a box around the boss, not a circle, so the corners reach farther than `radius`. `centerRadius` is a true distance.
- The boss is locked in place for the windup plus `duration`. At the defaults that is about 11.5 s of standing still, so a shorter `duration` makes the boss less passive.
- A glass-break sound ends the cast.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the cast ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [freeze](freeze) · [shockwave](shockwave)
