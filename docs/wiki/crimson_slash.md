<!-- role: Ranged | summary: Waves of red claws race along the ground at the target, ending in a blast. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

After a short windup the boss **sends a series of crimson claws** along the ground toward its target. Each one is wider and hits a little harder than the last. When the last claw reaches the end of its path it explodes.

<!-- diagram: line length=16 width=3 label="claws" -->
![Hit area](images/crimson_slash-area.svg)

> [!TIP]
> **How players beat it:** step out of the claw's line or jump it. A claw is aimed when it is launched, so keep moving between claws. Stay away from the last claw's end point, which is where the blast happens.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `damage` | `12.0` | 6 to 16 | Damage of the first claw. Each next claw adds 20% (claw 2 deals 1.2 times, claw 3 deals 1.4 times). The final blast deals 1.5 times at the centre. It ignores armor. Multiplied by the boss's ability damage scale. |
| `range` | `16.0` | 10 to 24 | How far each claw travels, in blocks. Also sets the start distance (`range` + 4). |
| `clawCount` | `3` | 2 to 5 | Number of claws. More claws mean a longer cast and a wider last claw. At least `1`, lower values are raised to `1`. |
| `clawSpeed` | `1.2` | 0.8 to 2 | Blocks each claw moves per step (about 12 blocks a second). Faster claws are harder to dodge. At least `0.1`, lower values are raised to `0.1`. |
| `explosionRadius` | `5.0` | 3 to 8 | Radius of the final blast in blocks. Damage and knockback fade to 0 at the edge. |
| `delayBetweenClaws` | `12` | 6 to 20 | Pause after one claw finishes before the next one launches, in steps. `12` is about 1.2 s. Shorter pauses give players less time to reposition. At least `1`, lower values are raised to `1`. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test in your arena.

```json
{ "type": "crimson_slash", "cooldownTicks": 140, "params": { "taunt": "&4Taste my claws." } }
```

**Two claws** for an early phase: slow, with long gaps.

```json
{
  "type": "crimson_slash",
  "cooldownTicks": 200,
  "params": { "clawCount": 2, "clawSpeed": 0.9, "damage": 8, "delayBetweenClaws": 18 }
}
```

**Claw barrage** for the last phase: five fast claws and a big blast.

```json
{
  "type": "crimson_slash",
  "cooldownTicks": 120,
  "params": {
    "clawCount": 5, "clawSpeed": 1.6, "damage": 12,
    "explosionRadius": 6.5, "delayBetweenClaws": 8
  }
}
```

## Timeline

<!-- timeline: Windup 1.5 | Claws 6.5 | cooldown=14 -->
![Timeline](images/crimson_slash-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 140`. It counts every 2nd tick, so `140` is about 14 s, and it starts after the blast. At the defaults the whole cast takes about 8 s.

## Details

- Hits players only (creative players take no damage anyway). A claw hits a given player once.
- Starts when the target is within `range` + 4 blocks. The boss keeps moving but keeps looking at the target.
- The windup before the first claw is a fixed 15 steps (about 1.5 s).
- Each claw starts from the boss's current position and flies in a straight, flat line toward where the target is at that moment. It does not turn afterwards.
- Claws do not stop at walls or on a hit. They fly their full `range`.
- A claw's hit box is a square of half-width `1.0 + 0.5 x claw number` (1, 1.5, 2 for the first three), from just below the boss's feet height to about 2.8 blocks above it.
- The blast is centred on the end of the last claw's path. Players inside `explosionRadius` take `damage` x 1.5 with a linear fade, and are knocked away (1.8 sideways and 0.8 up at the centre).
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the blast.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [slash_wave](slash_wave) · [fire_arrow](fire_arrow) · [charge](charge)
