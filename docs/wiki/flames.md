<!-- role: Special | summary: Visual only: flame particles swirl around the boss. -->
Flame particles burst around the boss for a few seconds, like a mob spawner fire. It does no damage and does not set anything on fire. Use it for atmosphere, for example to show a phase is "hot".

**How players beat it:** There is nothing to beat, it is cosmetic.

| | |
|---|---|
| Hits | Nothing |
| Damage | None |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a living target (any distance) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `3.0` | Half-width in blocks of the square the flames spread over, centred on the boss. `0` puts them all on the boss. No clamp. |
| `duration` | `60` | How long it lasts: `60`, about 6 s. `0` or less makes it end at once (only the sound plays). |
| `density` | `6` | Flame particles spawned per step (about 10 steps a second). `0` or less spawns none. |

## Example

```json
{ "type": "flames", "cooldownTicks": 80, "params": { "radius": 3.5, "duration": 60, "density": 8 } }
```

## Details

- Flames appear from the boss's feet up to 2 blocks high. Every 10 steps (about 1 s) a puff of smoke is added. A fire-charge sound plays when it starts.
- It holds no movement or look locks, so it runs alongside any other ability.
- There is no `taunt` setting. Use [random_message](random_message) for chat lines.
- `cooldownTicks` (default `60` when left out) starts when the effect ends. `80` is about 8 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [random_message](random_message), [Looks](Looks)
