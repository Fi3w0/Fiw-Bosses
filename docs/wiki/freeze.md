<!-- role: Control | summary: Holds everything near the boss in a frozen state for a few seconds. -->
The boss freezes every target close to it at the moment the cast starts. Frozen targets get the frost overlay and the vanilla freezing slowdown for the whole duration, while the boss keeps moving and fighting. Use it to set up a follow-up attack.

**How players beat it:** Stay outside `radius` when the cast starts. Targets are picked once at the start, so running away afterwards does not free you. A target that dies stops being tracked.

| | |
|---|---|
| Hits | Any mob or player the boss may hit, inside `radius` when the cast starts. Friendly-fire settings apply. |
| Damage | None from the ability itself. The frozen state can cause the small vanilla freeze damage. |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss's target is within `radius` blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `duration` | `60` | How long the freeze is held, in steps. `60` is about 6 s. At `0` or less the ability ends after its first step, but targets are still picked and the sound and particles still play. |
| `intensity` | `140` | The frozen-tick value written to every frozen target each step. `140` is the vanilla "fully frozen" level (frost overlay, slowdown and freeze damage). Lower values give a weaker slowdown and no freeze damage. No clamp. |
| `radius` | `8.0` | Blocks around the boss. Used both to start the ability (the boss's target must be inside it) and to pick who gets frozen. No clamp. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks. Only sent if at least one target was frozen. `&` colour codes work. |

## Example

```json
{ "type": "freeze", "cooldownTicks": 120, "params": { "duration": 80, "intensity": 140, "radius": 10.0, "taunt": "&b&lTime... stops." } }
```

## Details

- Targets are captured once when the ability starts: every living entity the boss may hit inside the sphere of `radius`, including the boss's current target.
- If nobody is found, the ability still runs its full `duration` doing nothing, then goes on cooldown. No taunt, no sound.
- Each step the frozen value is set again on every living target. Snowflake particles show who is frozen.
- If `duration` is more than 20, a glass-break sound plays 20 steps (about 2 s) before the end.
- The goal holds no movement or look locks, so it runs alongside other abilities.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the freeze ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [ice_crystal](ice_crystal), [pull](pull)
