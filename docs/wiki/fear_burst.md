<!-- role: Area | summary: Charges a ring, then bursts to shove everyone back and apply Darkness, Weakness and Slowness. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

A Warden-style fear pulse. The boss **stops and gathers a growing ring** of soul particles, then releases a sonic burst around itself. Everything nearby takes a little magic damage, is pushed away, and gets Darkness, Weakness and Slowness.

<!-- diagram: circle radius=10 label="burst" -->
![Hit area](images/fear_burst-area.svg)

> [!TIP]
> **How players beat it:** get outside the radius before the charge ends, or bring milk or a way to clear effects. The damage is small. The effects are the point.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `10.0` | 6 to 16 | Burst radius in blocks (a sphere around the boss). Raising it makes it harder to escape the burst. |
| `damage` | `4.0` | 2 to 10 | Magic damage to each victim. Ability multipliers apply. `0` or less means effects and knockback only. |
| `knockback` | `1.6` | 1 to 2.5 | Horizontal push away from the boss. A small upward push (0.25) is always added. |
| `windupTicks` | `24` | 16 to 36 | Charge before the burst, about 2.4 s. This is the players' warning: lower is harder. `0` bursts on the first step. |
| `darknessDuration` | `100` | 60 to 200 | Darkness I time in game ticks, so `100` is 5 s. `0` or less skips it. |
| `weaknessDuration` | `120` | 60 to 200 | Weakness I time in game ticks, `120` is 6 s. `0` or less skips it. |
| `slownessDuration` | `60` | 40 to 140 | Slowness II time in game ticks, `60` is 3 s. `0` or less skips it. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the charge starts. `&` colour codes work. |

## Examples

**Default, with a taunt.**

```json
{ "type": "fear_burst", "cooldownTicks": 180, "params": { "taunt": "&8Fear the dark." } }
```

**Light scare** for an early phase: small, short effects.

```json
{
  "type": "fear_burst",
  "cooldownTicks": 240,
  "params": { "radius": 7, "windupTicks": 32, "darknessDuration": 60, "weaknessDuration": 60, "slownessDuration": 40 }
}
```

**Dread** for the last phase: wide, fast, long effects.

```json
{
  "type": "fear_burst",
  "cooldownTicks": 130,
  "params": {
    "radius": 14, "damage": 8, "knockback": 2.0, "windupTicks": 18,
    "darknessDuration": 160, "weaknessDuration": 160, "slownessDuration": 100
  }
}
```

## Timeline

<!-- timeline: Charge 2.4 | Burst 0.8 | cooldown=18 -->
![Timeline](images/fear_burst-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 180`. It starts when the cast ends.

## Details

- **Who is hit:** any mob the boss may hit, including creative players. Friendly-fire settings apply.
- **Starts when:** the target is within `radius` + 4 blocks. The boss stands still while casting.
- **Timing at the defaults:** the ring grows for about 2.4 s, the burst happens right after, and the cast ends about 0.8 s later (about 3.3 s in total).
- **Effect durations are real game ticks.** They are not doubled by the half-speed rule.
- **No line of sight needed:** walls do not block the burst.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [last_breath](last_breath)
