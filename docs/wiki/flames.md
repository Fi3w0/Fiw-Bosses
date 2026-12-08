<!-- role: Special | summary: Visual only: flame particles swirl around the boss. -->
![role: Special](https://img.shields.io/badge/role-Special-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

Flame particles burst around the boss for a few seconds, like a mob spawner fire. It **does no damage and does not set anything on fire**. Use it for atmosphere, for example to show a phase is "hot".

<!-- diagram: self label="flames" -->
![Hit area](images/flames-area.svg)

> [!TIP]
> **How players beat it:** there is nothing to beat, it is cosmetic. Treat it as a hint that the boss is in a stronger phase.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `3.0` | 2 to 5 | Half-width in blocks of the square the flames spread over, centred on the boss. `0` puts them all on the boss. No clamp. |
| `duration` | `60` | 40 to 100 | How long it lasts: `60`, about 6 s. `0` or less makes it end at once (only the sound plays). |
| `density` | `6` | 3 to 12 | Flame particles spawned per step (about 10 steps a second). Higher looks thicker and costs more particles. `0` or less spawns none. |

## Examples

**Default.** A simple fire aura.

```json
{"type": "flames", "cooldownTicks": 60}
```

**Early phase:** a faint glow.

```json
{
  "type": "flames",
  "cooldownTicks": 120,
  "params": {
    "radius": 2.0,
    "duration": 40,
    "density": 3
  }
}
```

**Last phase:** a big roaring blaze.

```json
{
  "type": "flames",
  "cooldownTicks": 80,
  "params": {
    "radius": 4.0,
    "duration": 100,
    "density": 10
  }
}
```

## Timeline

<!-- timeline: Flames 6 | cooldown=6 -->
![Timeline](images/flames-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 60` (the default when left out), counted after the effect ends.

## Details

- Hits nothing and does no damage. Starts when the boss has a living target (any distance). It keeps moving and fighting while it runs.
- Flames appear from the boss's feet up to 2 blocks high. Every 10 steps (about 1 s) a puff of smoke is added. A fire-charge sound plays when it starts.
- It holds no movement or look locks, so it runs alongside any other ability.
- There is no `taunt` setting. Use [random_message](random_message) for chat lines.
- `cooldownTicks` (default `60` when left out) starts when the effect ends. `80` is about 8 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [random_message](random_message) · [Looks](Looks)
