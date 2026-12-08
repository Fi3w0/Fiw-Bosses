<!-- role: Control | summary: Holds everything near the boss in a frozen state for a few seconds. -->
![role: Control](https://img.shields.io/badge/role-Control-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **freezes every target close to it** the moment the cast starts. Frozen targets get the frost overlay and the vanilla freezing slowdown for the whole duration, while the boss keeps moving and fighting. Use it to set up a follow-up attack: a slowed player is easy to hit.

<!-- diagram: circle radius=8 label="freeze" -->
![Hit area](images/freeze-area.svg)

> [!TIP]
> **How players beat it:** stay outside `radius` when the cast starts. Targets are picked once at the start, so running away afterwards does not free you. A target that dies stops being tracked.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `duration` | `60` | 40 to 120 | How long the freeze is held, in steps. `60` is about 6 s. Longer holds are brutal. At `0` or less the ability ends after its first step, but targets are still picked and the sound and particles still play. |
| `intensity` | `140` | 100 to 140 | The frozen-tick value written to every frozen target each step. `140` is the vanilla "fully frozen" level (frost overlay, slowdown and freeze damage). Lower values give a weaker slowdown and no freeze damage. At least `1`, lower values are raised to `1`. |
| `radius` | `8.0` | 5 to 14 | Blocks around the boss. Used both to start the ability (the boss's target must be inside it) and to pick who gets frozen. Bigger means fewer places to hide. No clamp. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks. Only sent if at least one target was frozen. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test in your arena.

```json
{ "type": "freeze", "cooldownTicks": 120, "params": { "taunt": "&b&lTime... stops." } }
```

**Short chill** for an early phase: small radius, brief hold.

```json
{
  "type": "freeze",
  "cooldownTicks": 200,
  "params": { "duration": 40, "radius": 6.0, "intensity": 100 }
}
```

**Deep freeze** for the last phase: wide, long, fully frozen.

```json
{
  "type": "freeze",
  "cooldownTicks": 100,
  "params": { "duration": 100, "radius": 12.0, "intensity": 140 }
}
```

## Timeline

<!-- timeline: Freeze 6 | cooldown=12 -->
![Timeline](images/freeze-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 120`. It counts every 2nd tick, so `120` is about 12 s, and it starts after the freeze ends.

## Details

- Targets are captured once when the ability starts: every living entity the boss may hit inside the sphere of `radius`, including the boss's current target. Friendly-fire settings apply.
- If nobody is found, the ability still runs its full `duration` doing nothing, then goes on cooldown. No taunt, no sound.
- Each step the frozen value is set again on every living target. Snowflake particles show who is frozen.
- If `duration` is more than 20, a glass-break sound plays 20 steps (about 2 s) before the end.
- The ability does no damage itself. The frozen state can cause the small vanilla freeze damage.
- The goal holds no movement or look locks, so it runs alongside other abilities.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the freeze ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [ice_crystal](ice_crystal) · [pull](pull)
